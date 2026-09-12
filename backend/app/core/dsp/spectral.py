"""
WaveScope Spectral Analysis Engine
Implements Welch's PSD, Hann windowing, STFT Spectrogram, and Power Metrics.
"""

import numpy as np
from scipy import signal as sig
from typing import Dict, Any, Tuple, Optional


def compute_power_metrics(samples: np.ndarray, impedance_ohms: float = 50.0) -> Dict[str, float]:
    """
    Computes RMS power, peak power, crest factor, and dBFS/dBm metrics.
    """
    mag_sq = np.abs(samples) ** 2
    p_mean_v2 = float(np.mean(mag_sq))
    p_peak_v2 = float(np.max(mag_sq))
    
    # dBFS (0 dBFS is full scale sinusoid peak at 1.0)
    dbfs_rms = 10.0 * np.log10(p_mean_v2 + 1e-15)
    dbfs_peak = 10.0 * np.log10(p_peak_v2 + 1e-15)
    crest_factor_db = dbfs_peak - dbfs_rms

    # dBm across 50 Ohm reference impedance
    # P_watts = V_rms^2 / R -> P_mW = P_watts * 1000
    p_watts = p_mean_v2 / impedance_ohms
    dbm = 10.0 * np.log10((p_watts * 1000.0) + 1e-15)

    return {
        "p_mean_linear": p_mean_v2,
        "p_peak_linear": p_peak_v2,
        "dbfs_rms": round(dbfs_rms, 2),
        "dbfs_peak": round(dbfs_peak, 2),
        "crest_factor_db": round(crest_factor_db, 2),
        "power_dbm": round(dbm, 2),
    }


def compute_welch_psd(
    iq_samples: np.ndarray,
    sample_rate: float,
    nperseg: int = 1024,
    noverlap: Optional[int] = None,
    window: str = "hann",
) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Computes statistically consistent Power Spectral Density via Welch's method.
    Reduces variance and suppresses sidelobes to -31.5 dB.
    Returns (shifted_freqs_hz, shifted_psd_db, metrics).
    """
    if noverlap is None:
        noverlap = nperseg // 2  # 50% overlap standard

    # Welch PSD using scipy.signal
    freqs, psd_linear = sig.welch(
        iq_samples,
        fs=sample_rate,
        window=window,
        nperseg=nperseg,
        noverlap=noverlap,
        return_onesided=False,
        scaling="density",
    )

    # Shift zero-frequency DC to center of spectrum
    freqs_shifted = np.fft.fftshift(freqs)
    psd_shifted = np.fft.fftshift(psd_linear)
    psd_db = 10.0 * np.log10(psd_shifted + 1e-18)

    # Find peak frequency and magnitude
    peak_idx = int(np.argmax(psd_shifted))
    peak_freq_hz = float(freqs_shifted[peak_idx])
    peak_power_db = float(psd_db[peak_idx])

    metrics = {
        "peak_freq_hz": peak_freq_hz,
        "peak_power_db": round(peak_power_db, 2),
        "n_bins": len(freqs_shifted),
        "resolution_hz": float(sample_rate / nperseg),
    }

    return freqs_shifted, psd_db, metrics


def compute_spectrogram(
    iq_samples: np.ndarray,
    sample_rate: float,
    nperseg: int = 512,
    noverlap: Optional[int] = None,
    max_time_slices: int = 500,
) -> Dict[str, Any]:
    """
    Computes time-frequency waterfall spectrogram matrix.
    Subsamples time slices if signal is too long to maintain sub-second response.
    """
    if noverlap is None:
        noverlap = nperseg // 2

    freqs, times, Sxx = sig.spectrogram(
        iq_samples,
        fs=sample_rate,
        window="hann",
        nperseg=nperseg,
        noverlap=noverlap,
        return_onesided=False,
        scaling="density",
        mode="psd",
    )

    # Shift frequency axis to center DC
    freqs_shifted = np.fft.fftshift(freqs)
    Sxx_shifted = np.fft.fftshift(Sxx, axes=0)
    Sxx_db = 10.0 * np.log10(Sxx_shifted + 1e-15)

    # Downsample time axis if exceeding maximum display resolution
    if Sxx_db.shape[1] > max_time_slices:
        step = int(np.ceil(Sxx_db.shape[1] / max_time_slices))
        times = times[::step]
        Sxx_db = Sxx_db[:, ::step]

    return {
        "frequencies_hz": freqs_shifted.tolist(),
        "times_s": times.tolist(),
        "spectrogram_db": Sxx_db.tolist(),
        "min_db": float(np.min(Sxx_db)),
        "max_db": float(np.max(Sxx_db)),
    }
