"""
WaveScope WAV Audio Parser & SDR I/Q Reconstructor
Handles 8, 16, 24, 32-bit PCM audio and auto-detects stereo IQ captures.
"""

import os
import struct
import numpy as np
from pathlib import Path
from typing import Tuple, Dict, Any, Optional


class WAVParser:
    """
    Forensic WAV parser with RIFF chunk inspection and SDR stereo I/Q detection.
    """

    @staticmethod
    def parse_header(file_path: str) -> Dict[str, Any]:
        """
        Directly parses the RIFF WAVE binary header to prevent library obfuscation.
        """
        with open(file_path, "rb") as f:
            riff = f.read(4)
            if riff != b"RIFF":
                raise ValueError("Invalid WAV file: missing 'RIFF' signature")

            file_size_minus_8 = struct.unpack("<I", f.read(4))[0]
            wave = f.read(4)
            if wave != b"WAVE":
                raise ValueError("Invalid WAV file: missing 'WAVE' identifier")

            # Iterate through subchunks
            fmt_parsed = False
            metadata = {
                "file_size": file_size_minus_8 + 8,
                "audio_format": None,
                "num_channels": None,
                "sample_rate": None,
                "byte_rate": None,
                "block_align": None,
                "bits_per_sample": None,
                "data_size": None,
            }

            while True:
                chunk_id = f.read(4)
                if not chunk_id or len(chunk_id) < 4:
                    break
                chunk_size = struct.unpack("<I", f.read(4))[0]

                if chunk_id == b"fmt ":
                    fmt_data = f.read(chunk_size)
                    audio_fmt, channels, sr, byte_rate, block_align, bits = struct.unpack(
                        "<HHIIHH", fmt_data[:16]
                    )
                    metadata.update({
                        "audio_format": audio_fmt,  # 1 = PCM, 3 = IEEE Float
                        "num_channels": channels,
                        "sample_rate": sr,
                        "byte_rate": byte_rate,
                        "block_align": block_align,
                        "bits_per_sample": bits,
                    })
                    fmt_parsed = True
                elif chunk_id == b"data":
                    metadata["data_size"] = chunk_size
                    # Stop here, data begins at current file position
                    metadata["data_offset"] = f.tell()
                    break
                else:
                    # Skip other chunks (e.g. LIST, ID3)
                    f.seek(chunk_size, os.SEEK_CUR)

            if not fmt_parsed:
                raise ValueError("Incomplete WAV: missing 'fmt ' subchunk")

            return metadata

    @classmethod
    def read_audio(
        cls, file_path: str, max_duration_s: Optional[float] = None
    ) -> Tuple[np.ndarray, int, Dict[str, Any]]:
        """
        Reads audio samples into float32 array normalized to [-1.0, 1.0].
        Returns (samples, sample_rate, metadata).
        """
        meta = cls.parse_header(file_path)
        sr = meta["sample_rate"]
        channels = meta["num_channels"]
        bits = meta["bits_per_sample"]
        data_offset = meta.get("data_offset", 44)
        data_size = meta.get("data_size", os.path.getsize(file_path) - data_offset)

        bytes_per_frame = channels * (bits // 8)
        total_frames = data_size // bytes_per_frame

        if max_duration_s is not None:
            max_frames = int(sr * max_duration_s)
            frames_to_read = min(total_frames, max_frames)
        else:
            frames_to_read = total_frames

        # Record the true capture extent so callers can report honest coverage.
        # The 30 s forensic default truncates long captures, and presenting a
        # prefix analysis as a complete one is a correctness failure for a tool
        # that reports evidence.
        meta["total_frames"] = int(total_frames)
        meta["analyzed_frames"] = int(frames_to_read)
        meta["truncated"] = bool(frames_to_read < total_frames)

        bytes_to_read = frames_to_read * bytes_per_frame

        with open(file_path, "rb") as f:
            f.seek(data_offset)
            raw_bytes = f.read(bytes_to_read)

        if bits == 16:
            data = np.frombuffer(raw_bytes, dtype=np.int16).astype(np.float32) / 32768.0
        elif bits == 32 and meta["audio_format"] == 3:
            data = np.frombuffer(raw_bytes, dtype=np.float32).copy()
        elif bits == 32 and meta["audio_format"] == 1:
            data = np.frombuffer(raw_bytes, dtype=np.int32).astype(np.float32) / 2147483648.0
        elif bits == 8:
            data = (np.frombuffer(raw_bytes, dtype=np.uint8).astype(np.float32) - 128.0) / 128.0
        else:
            # Fallback for 24-bit using soundfile or byte expansion
            try:
                import soundfile as sf
                data, sr = sf.read(file_path, dtype="float32")
                if max_duration_s:
                    data = data[: int(sr * max_duration_s)]
                meta["is_sdr_iq"] = cls.is_likely_sdr_iq(data)
                return data, sr, meta
            except ImportError:
                raise ValueError(f"Bit depth {bits} requires soundfile package")

        if channels > 1:
            data = data.reshape(-1, channels)

        meta["duration_s"] = len(data) / sr if channels == 1 else len(data) / sr
        meta["is_sdr_iq"] = cls.is_likely_sdr_iq(data) if channels == 2 else False

        return data, sr, meta

    @classmethod
    def is_likely_sdr_iq(cls, stereo_data: np.ndarray) -> bool:
        """
        Determines if a stereo WAV file is actually an SDR IQ recording (L=I, R=Q).
        IQ signals have nearly 90-degree phase shift and similar channel power.
        """
        if stereo_data.ndim != 2 or stereo_data.shape[1] != 2:
            return False

        left = stereo_data[:, 0]
        right = stereo_data[:, 1]

        # Check power parity: I and Q channels usually have very similar power (<3 dB difference)
        p_l = np.mean(left**2) + 1e-12
        p_r = np.mean(right**2) + 1e-12
        power_ratio_db = abs(10 * np.log10(p_l / p_r))

        # Check cross-correlation at lag 0 vs 90 degrees
        corr_0 = np.mean(left * right) / (np.sqrt(p_l * p_r))

        # In natural audio, left and right have high correlation (corr_0 > 0.7)
        # In IQ signals, I and Q are orthogonal, so corr_0 is near 0 (|corr_0| < 0.25)
        if power_ratio_db < 2.5 and abs(corr_0) < 0.35:
            return True

        return False

    @classmethod
    def extract_iq_from_stereo(cls, stereo_data: np.ndarray) -> np.ndarray:
        """Converts stereo (L=I, R=Q) into complex IQ array."""
        if stereo_data.ndim != 2 or stereo_data.shape[1] != 2:
            raise ValueError("Stereo data required to reconstruct IQ signal")
        return (stereo_data[:, 0] + 1j * stereo_data[:, 1]).astype(np.complex64)
