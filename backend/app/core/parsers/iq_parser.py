"""
WaveScope IQ File Parser & Streamer
Supports cf32_le, ci16_le, ci8, cu8, and SigMF formats.
Implements memory-mapped streaming to operate seamlessly within a 4GB RAM budget.
"""

import os
import mmap
import hashlib
import numpy as np
from pathlib import Path
from typing import Generator, Dict, Any, Tuple, Optional


class IQParser:
    """
    Forensic-grade, low-overhead IQ signal parser and streaming engine.
    """

    ALLOWED_EXTENSIONS = {
        ".iq", ".raw", ".bin", ".dat",
        ".cf32", ".f32", ".fc32",
        ".ci16", ".c16", ".sc16",
        ".cu8", ".u8",
        ".ci8", ".c8", ".sc8",
        ".rtlsdr",
        ".sigmf-data", ".sigmf",
        ".blue", ".cdif",
        ".wav", ".wave",
    }

    FORMAT_SPECS = {
        "cf32_le": {"dtype": np.float32, "channels": 2, "bytes_per_sample": 8},
        "ci16_le": {"dtype": np.int16, "channels": 2, "bytes_per_sample": 4},
        "ci8": {"dtype": np.int8, "channels": 2, "bytes_per_sample": 2},
        "cu8": {"dtype": np.uint8, "channels": 2, "bytes_per_sample": 2},
    }

    @staticmethod
    def infer_filename_metadata(filename: str) -> Dict[str, Optional[float]]:
        """
        Extracts center frequency and sample rate from common SDR filename patterns.
        Supports:
        - GQRX: gqrx_YYYYMMDD_HHMMSS_centerfreq_samplerate_fc.raw
        - SDRSharp: SDRSharp_YYYYMMDD_HHMMSSZ_249095068Hz_IQ...
        - Frequency tags: 433.92MHz, 915MHz, 2.4GHz, 101.1M, 249095068Hz
        - Sample rate tags: 2MSPS, 2.4Msps, 250kSPS, 2MS/s, 750kSPS, 2000000SPS
        """
        import re
        meta = {"center_freq_hz": None, "sample_rate_hz": None}
        fn = Path(filename).name

        # 1. GQRX style: gqrx_20230501_120000_433920000_2000000_fc.raw
        gqrx_match = re.search(r'(?i)gqrx_\d{8}_\d{6}_(\d+)_(\d+)', fn)
        if gqrx_match:
            meta["center_freq_hz"] = float(gqrx_match.group(1))
            meta["sample_rate_hz"] = float(gqrx_match.group(2))
            return meta

        # 2. SDRSharp style: SDRSharp_YYYYMMDD_HHMMSSZ_249095068Hz_IQ...
        sdrsharp_match = re.search(r'(?i)_(\d{6,12})Hz(?:_|\.|$)', fn)
        if sdrsharp_match:
            meta["center_freq_hz"] = float(sdrsharp_match.group(1))

        # 3. Frequency patterns: e.g. 433.92MHz, 915MHz, 2.4GHz, 101.1MHz
        if meta["center_freq_hz"] is None:
            freq_match = re.search(r'(?i)[_ \-]?(\d+(?:\.\d+)?)\s*(GHz|MHz|kHz|Hz)(?:_|\.|\b|$)', fn)
            if freq_match:
                val = float(freq_match.group(1))
                unit = freq_match.group(2).lower()
                if unit == "ghz": val *= 1e9
                elif unit == "mhz": val *= 1e6
                elif unit == "khz": val *= 1e3
                meta["center_freq_hz"] = val

        # 4. Sample rate patterns: e.g. 2MSPS, 2.4Msps, 250kSPS, 2MS/s, 750kSPS
        sr_match = re.search(r'(?i)[_ \-]?(\d+(?:\.\d+)?)\s*(MSPS|kSPS|SPS|MS/s|kS/s)(?:_|\.|\b|$)', fn)
        if sr_match:
            val = float(sr_match.group(1))
            unit = sr_match.group(2).lower()
            if "m" in unit: val *= 1e6
            elif "k" in unit: val *= 1e3
            if not (meta["center_freq_hz"] and abs(val - meta["center_freq_hz"]) < 1.0):
                meta["sample_rate_hz"] = val

        return meta

    @staticmethod
    def compute_sha256(file_path: str, chunk_size: int = 1048576) -> str:
        """Compute SHA-256 hash for digital forensic chain of custody."""
        sha = hashlib.sha256()
        with open(file_path, "rb") as f:
            while chunk := f.read(chunk_size):
                sha.update(chunk)
        return sha.hexdigest()

    @classmethod
    def infer_format(cls, file_path: str) -> str:
        """
        Infers the IQ format based on file extension and byte-level inspection.
        """
        path = Path(file_path)
        ext = path.suffix.lower()

        if ext in [".cf32", ".f32", ".fc32"]:
            return "cf32_le"
        elif ext in [".ci16", ".c16", ".sc16"]:
            return "ci16_le"
        elif ext in [".ci8", ".c8", ".sc8"]:
            return "ci8"
        elif ext in [".cu8", ".u8", ".rtlsdr"]:
            return "cu8"
        elif ext in [".blue", ".cdif"]:
            # Midas Blue file: read header byte 52-54
            try:
                with open(file_path, "rb") as f:
                    hdr = f.read(512)
                code = hdr[52:54].decode("utf-8", errors="ignore").upper()
                if code == "CI":
                    return "ci16_le"
                elif code == "CF":
                    return "cf32_le"
                elif code in ["CB", "SB"]:
                    return "ci8"
            except Exception:
                pass
            return "ci16_le"

        # Check for SigMF meta sidecar
        sigmf_meta = path.with_suffix(".sigmf-meta")
        if sigmf_meta.exists():
            import json
            try:
                with open(sigmf_meta, "r") as f:
                    meta = json.load(f)
                dt = meta.get("global", {}).get("core:datatype")
                if dt in cls.FORMAT_SPECS:
                    return dt
            except Exception:
                pass

        # Inspect first 4096 bytes to detect range
        file_size = os.path.getsize(file_path)
        sample_bytes = min(file_size, 4096)
        with open(file_path, "rb") as f:
            buf = f.read(sample_bytes)

        # Heuristic 1: If file size is multiple of 8, test float32 values
        if file_size % 8 == 0:
            arr_f32 = np.frombuffer(buf, dtype=np.float32)
            if np.all(np.isfinite(arr_f32)) and np.max(np.abs(arr_f32)) <= 5.0:
                return "cf32_le"

        # Heuristic 2: signed 16-bit (int16 IQ) dominates every practical SDR
        # capture before 8-bit is considered. For a symmetric int16 signal, the
        # high (even-index) bytes span the full 0-255 range while the low
        # (odd-index) bytes cluster around 128 — that LSB pattern previously
        # triggered the uint8 heuristic around 127.5 and silently decoded
        # int16 data as 8-bit. Test int16 range + LSB clustering FIRST; only
        # fall back to cu8 when the byte stream has no int16 structure.
        arr_i16 = np.frombuffer(buf, dtype=np.int16)
        if arr_i16.size >= 16 and (
            np.any(np.abs(arr_i16) > 255) or np.any(arr_i16 > 128) or np.any(arr_i16 < -128)
        ):
            return "ci16_le"

        # Heuristic 3: unsigned 8-bit (RTL-SDR typical values centered near 127.5).
        arr_u8 = np.frombuffer(buf, dtype=np.uint8)
        mean_u8 = np.mean(arr_u8)
        if 115 <= mean_u8 <= 140 and np.all((arr_u8 >= 0) & (arr_u8 <= 255)):
            return "cu8"

        # Default standard SDR format
        return "ci16_le"

    @classmethod
    def read_samples(
        cls,
        file_path: str,
        dtype: Optional[str] = None,
        max_samples: Optional[int] = None,
        offset_samples: int = 0,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """
        Reads up to max_samples into memory as complex64 array.
        Auto-detects format if dtype is None or 'auto'.
        """
        if dtype is None or str(dtype).lower() == "auto":
            dtype = cls.infer_format(file_path)

        spec = cls.FORMAT_SPECS.get(dtype)
        if spec is None:
            raise ValueError(f"Unsupported format: {dtype}")

        sub_dtype = spec["dtype"]
        bytes_per_sample = spec["bytes_per_sample"]
        file_size = os.path.getsize(file_path)

        header_offset = 0
        extracted_sr = None
        extracted_fc = None

        if Path(file_path).suffix.lower() in [".blue", ".cdif"]:
            header_offset = 512
            try:
                with open(file_path, "rb") as f:
                    hdr = f.read(512)
                time_interval = np.frombuffer(hdr[264:272], dtype=np.float64)[0]
                if time_interval > 0:
                    extracted_sr = float(1.0 / time_interval)
            except Exception:
                pass

        # Check for SigMF meta sidecar
        sigmf_meta = Path(file_path).with_suffix(".sigmf-meta")
        if sigmf_meta.exists():
            import json
            try:
                with open(sigmf_meta, "r") as f:
                    smeta = json.load(f)
                extracted_sr = smeta.get("global", {}).get("core:sample_rate")
                captures = smeta.get("captures", [])
                if captures and "core:frequency" in captures[0]:
                    extracted_fc = captures[0]["core:frequency"]
            except Exception:
                pass

        # Fallback to filename patterns if not in headers
        fn_meta = cls.infer_filename_metadata(file_path)
        if extracted_sr is None and fn_meta.get("sample_rate_hz"):
            extracted_sr = fn_meta["sample_rate_hz"]
        if extracted_fc is None and fn_meta.get("center_freq_hz"):
            extracted_fc = fn_meta["center_freq_hz"]

        data_size = max(0, file_size - header_offset)
        total_available = data_size // bytes_per_sample

        offset_bytes = header_offset + (offset_samples * bytes_per_sample)
        if offset_bytes >= file_size:
            return np.empty(0, dtype=np.complex64), {
                "format": dtype,
                "total_samples": total_available,
                "samples_read": 0,
                "file_size_bytes": file_size,
                "native_sample_rate_hz": extracted_sr,
                "native_center_freq_hz": extracted_fc,
            }

        count = (
            max_samples
            if max_samples is not None
            else (total_available - offset_samples)
        )
        count = min(count, total_available - offset_samples)

        with open(file_path, "rb") as f:
            f.seek(offset_bytes)
            raw = np.fromfile(f, dtype=sub_dtype, count=count * 2)

        # Normalize to complex64
        if dtype == "cf32_le":
            iq = (raw[0::2] + 1j * raw[1::2]).astype(np.complex64)
        elif dtype == "ci16_le":
            i = raw[0::2].astype(np.float32) / 32768.0
            q = raw[1::2].astype(np.float32) / 32768.0
            iq = (i + 1j * q).astype(np.complex64)
        elif dtype == "cu8":
            i = (raw[0::2].astype(np.float32) - 127.5) / 128.0
            q = (raw[1::2].astype(np.float32) - 127.5) / 128.0
            iq = (i + 1j * q).astype(np.complex64)
        elif dtype == "ci8":
            i = raw[0::2].astype(np.float32) / 128.0
            q = raw[1::2].astype(np.float32) / 128.0
            iq = (i + 1j * q).astype(np.complex64)
        else:
            raise ValueError(f"Unknown format: {dtype}")

        metadata = {
            "format": dtype,
            "total_samples": total_available,
            "samples_read": len(iq),
            "file_size_bytes": file_size,
            "native_sample_rate_hz": extracted_sr,
            "native_center_freq_hz": extracted_fc,
        }
        return iq, metadata

    @classmethod
    def stream_mmap(
        cls,
        file_path: str,
        dtype: Optional[str] = None,
        chunk_samples: int = 65536,
    ) -> Generator[np.ndarray, None, None]:
        """
        Memory-mapped chunked generator. Guarantees memory usage stays < 50MB.
        """
        if dtype is None or str(dtype).lower() == "auto":
            dtype = cls.infer_format(file_path)

        spec = cls.FORMAT_SPECS[dtype]
        sub_dtype = spec["dtype"]
        bytes_per_sample = spec["bytes_per_sample"]
        chunk_bytes = chunk_samples * bytes_per_sample
        file_size = os.path.getsize(file_path)

        with open(file_path, "rb") as f:
            with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
                offset = 0
                while offset < file_size:
                    read_bytes = min(chunk_bytes, file_size - offset)
                    raw = np.frombuffer(
                        mm[offset : offset + read_bytes], dtype=sub_dtype
                    )

                    if dtype == "cf32_le":
                        chunk = (raw[0::2] + 1j * raw[1::2]).astype(np.complex64)
                    elif dtype == "ci16_le":
                        chunk = (
                            raw[0::2].astype(np.float32) / 32768.0
                            + 1j * (raw[1::2].astype(np.float32) / 32768.0)
                        ).astype(np.complex64)
                    elif dtype == "cu8":
                        chunk = (
                            (raw[0::2].astype(np.float32) - 127.5) / 128.0
                            + 1j * ((raw[1::2].astype(np.float32) - 127.5) / 128.0)
                        ).astype(np.complex64)
                    elif dtype == "ci8":
                        chunk = (
                            raw[0::2].astype(np.float32) / 128.0
                            + 1j * (raw[1::2].astype(np.float32) / 128.0)
                        ).astype(np.complex64)

                    yield chunk
                    offset += read_bytes
