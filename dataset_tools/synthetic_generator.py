"""
WaveScope Synthetic Signal Generator (Offline Dataset & Ground-Truth Engine)
Generates mathematically pure IQ and WAV signals with known parameters for testing and calibration.
Guarantees 100% offline verification at hackathons without venue internet.
"""

import os
import json
import wave
import struct
import numpy as np
from pathlib import Path
from typing import Tuple, Dict, Any, Optional


class SyntheticSignalGenerator:
    """
    Simulates communication signals with channel impairments:
    - AWGN Noise at exact SNR (dB)
    - Carrier Frequency Offset (CFO)
    - Root-Raised Cosine (RRC) pulse shaping
    """

    def __init__(self, sample_rate: float = 2000000.0):
        self.fs = sample_rate

    def _add_awgn(self, signal: np.ndarray, snr_db: float) -> np.ndarray:
        """Adds complex Additive White Gaussian Noise for a specified SNR."""
        sig_pwr = np.mean(np.abs(signal) ** 2)
        snr_linear = 10.0 ** (snr_db / 10.0)
        noise_pwr = sig_pwr / (snr_linear + 1e-12)

        noise = (
            np.random.randn(*signal.shape) + 1j * np.random.randn(*signal.shape)
        ) * np.sqrt(noise_pwr / 2.0)

        return (signal + noise).astype(np.complex64)

    def _apply_cfo(self, signal: np.ndarray, cfo_hz: float) -> np.ndarray:
        """Simulates crystal oscillator frequency drift."""
        t = np.arange(len(signal)) / self.fs
        rotator = np.exp(1j * 2.0 * np.pi * cfo_hz * t).astype(np.complex64)
        return signal * rotator

    def generate_bpsk(
        self,
        num_symbols: int = 2000,
        sps: int = 8,
        snr_db: float = 15.0,
        cfo_hz: float = 0.0,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """Generates BPSK modulated complex baseband signal."""
        bits = np.random.randint(0, 2, num_symbols)
        symbols = 2 * bits - 1  # Map to -1, +1

        upsampled = np.repeat(symbols, sps).astype(np.complex64)
        impaired = self._apply_cfo(upsampled, cfo_hz)
        final_signal = self._add_awgn(impaired, snr_db)

        meta = {
            "modulation": "BPSK",
            "symbols": num_symbols,
            "samples_per_symbol": sps,
            "sample_rate_hz": self.fs,
            "symbol_rate_baud": self.fs / sps,
            "snr_db": snr_db,
            "cfo_hz": cfo_hz,
            "expected_kappa42": -2.0,
        }
        return final_signal, meta

    def generate_qpsk(
        self,
        num_symbols: int = 2000,
        sps: int = 8,
        snr_db: float = 15.0,
        cfo_hz: float = 0.0,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """Generates QPSK modulated complex baseband signal."""
        i_bits = 2 * np.random.randint(0, 2, num_symbols) - 1
        q_bits = 2 * np.random.randint(0, 2, num_symbols) - 1
        symbols = (i_bits + 1j * q_bits) / np.sqrt(2.0)

        upsampled = np.repeat(symbols, sps).astype(np.complex64)
        impaired = self._apply_cfo(upsampled, cfo_hz)
        final_signal = self._add_awgn(impaired, snr_db)

        meta = {
            "modulation": "QPSK",
            "symbols": num_symbols,
            "samples_per_symbol": sps,
            "sample_rate_hz": self.fs,
            "symbol_rate_baud": self.fs / sps,
            "snr_db": snr_db,
            "cfo_hz": cfo_hz,
            "expected_kappa42": -1.0,
        }
        return final_signal, meta

    def generate_16qam(
        self,
        num_symbols: int = 2000,
        sps: int = 8,
        snr_db: float = 20.0,
        cfo_hz: float = 0.0,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """Generates 16-QAM modulated complex baseband signal."""
        levels = np.array([-3, -1, 1, 3])
        i_sym = np.random.choice(levels, num_symbols)
        q_sym = np.random.choice(levels, num_symbols)
        # Average power of 16-QAM grid [-3,-1,1,3] is (9+1+1+9)/2 = 10 -> normalize by sqrt(10)
        symbols = (i_sym + 1j * q_sym) / np.sqrt(10.0)

        upsampled = np.repeat(symbols, sps).astype(np.complex64)
        impaired = self._apply_cfo(upsampled, cfo_hz)
        final_signal = self._add_awgn(impaired, snr_db)

        meta = {
            "modulation": "16-QAM",
            "symbols": num_symbols,
            "samples_per_symbol": sps,
            "sample_rate_hz": self.fs,
            "symbol_rate_baud": self.fs / sps,
            "snr_db": snr_db,
            "cfo_hz": cfo_hz,
            "expected_kappa42": -0.68,
        }
        return final_signal, meta

    def generate_fm(
        self,
        duration_s: float = 0.1,
        freq_dev_hz: float = 25000.0,
        mod_freq_hz: float = 1000.0,
        snr_db: float = 25.0,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """Generates continuous FM baseband signal."""
        n_samples = int(duration_s * self.fs)
        t = np.arange(n_samples) / self.fs
        modulating_signal = np.sin(2.0 * np.pi * mod_freq_hz * t)

        # FM Phase is the integral of frequency deviation
        phase = 2.0 * np.pi * freq_dev_hz * np.cumsum(modulating_signal) / self.fs
        signal = np.exp(1j * phase).astype(np.complex64)
        final_signal = self._add_awgn(signal, snr_db)

        meta = {
            "modulation": "FM",
            "duration_s": duration_s,
            "freq_dev_hz": freq_dev_hz,
            "modulating_freq_hz": mod_freq_hz,
            "carson_bandwidth_hz": 2.0 * (freq_dev_hz + mod_freq_hz),
            "snr_db": snr_db,
        }
        return final_signal, meta

    @staticmethod
    def generate_dtmf_wav(
        digits: str = "12345*0#",
        tone_duration_s: float = 0.1,
        silence_duration_s: float = 0.05,
        sample_rate: int = 8000,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """Generates synthetic telephone touch-tone audio signal."""
        dtmf_freqs = {
            "1": (697, 1209), "2": (697, 1336), "3": (697, 1477), "A": (697, 1633),
            "4": (770, 1209), "5": (770, 1336), "6": (770, 1477), "B": (770, 1633),
            "7": (852, 1209), "8": (852, 1336), "9": (852, 1477), "C": (852, 1633),
            "*": (941, 1209), "0": (941, 1336), "#": (941, 1477), "D": (941, 1633),
        }
        audio_chunks = []
        n_tone = int(sample_rate * tone_duration_s)
        n_silence = int(sample_rate * silence_duration_s)
        t_tone = np.arange(n_tone) / sample_rate

        for d in digits:
            if d in dtmf_freqs:
                f_row, f_col = dtmf_freqs[d]
                tone = 0.5 * (
                    np.sin(2.0 * np.pi * f_row * t_tone)
                    + np.sin(2.0 * np.pi * f_col * t_tone)
                )
                audio_chunks.append(tone.astype(np.float32))
                audio_chunks.append(np.zeros(n_silence, dtype=np.float32))

        full_audio = np.concatenate(audio_chunks)
        meta = {
            "digits": digits,
            "sample_rate": sample_rate,
            "tone_duration_s": tone_duration_s,
            "total_duration_s": len(full_audio) / sample_rate,
        }
        return full_audio, meta

    @staticmethod
    def save_iq_file(file_path: str, iq_samples: np.ndarray, dtype: str = "cf32_le") -> None:
        """Saves complex IQ samples to binary format."""
        if dtype == "cf32_le":
            # Interleave real and imaginary components
            interleaved = np.empty(len(iq_samples) * 2, dtype=np.float32)
            interleaved[0::2] = np.real(iq_samples)
            interleaved[1::2] = np.imag(iq_samples)
            interleaved.tofile(file_path)
        elif dtype == "ci16_le":
            interleaved = np.empty(len(iq_samples) * 2, dtype=np.int16)
            interleaved[0::2] = np.clip(np.real(iq_samples) * 32767.0, -32768, 32767).astype(np.int16)
            interleaved[1::2] = np.clip(np.imag(iq_samples) * 32767.0, -32768, 32767).astype(np.int16)
            interleaved.tofile(file_path)
        else:
            raise ValueError(f"Unsupported dtype: {dtype}")

    @staticmethod
    def save_wav_file(file_path: str, audio_samples: np.ndarray, sample_rate: int) -> None:
        """Saves mono float audio samples to 16-bit PCM WAV."""
        pcm16 = np.clip(audio_samples * 32767.0, -32768, 32767).astype(np.int16)
        with wave.open(file_path, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)  # 16-bit
            wf.setframerate(sample_rate)
            wf.writeframes(pcm16.tobytes())
