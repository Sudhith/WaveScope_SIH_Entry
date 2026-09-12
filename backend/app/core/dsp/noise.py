"""
WaveScope Noise Floor & SNR Estimation Module
Implements Minimum Statistics and spectral integration for Signal-to-Noise Ratio.
"""

import numpy as np
from typing import Dict, Any, Tuple


def estimate_noise_floor_min_stats(
    psd_db: np.ndarray, percentile: float = 20.0
) -> float:
    """
    Estimates the static noise floor by taking the bottom percentile of the PSD.
    In RF captures, narrowband signals occupy <20% of the bins, so the 20th percentile
    reliably represents the receiver's thermal noise floor.
    """
    return float(np.percentile(psd_db, percentile))


def calculate_snr(
    psd_linear: np.ndarray, freqs_hz: np.ndarray, noise_floor_db: float
) -> Dict[str, float]:
    """
    Calculates overall Signal-to-Noise Ratio (SNR) in dB by integrating signal power
    above the estimated noise floor.
    """
    noise_floor_linear = 10.0 ** (noise_floor_db / 10.0)
    
    # Bins containing signal power (e.g. > 3dB above noise floor)
    signal_mask = psd_linear > (noise_floor_linear * 2.0)
    
    # Compatible trapezoidal integration (NumPy 2.0+ uses trapezoid)
    trapz_fn = getattr(np, "trapezoid", getattr(np, "trapz", None))
    
    if np.any(signal_mask):
        p_signal = trapz_fn(psd_linear[signal_mask] - noise_floor_linear, freqs_hz[signal_mask])
    else:
        p_signal = 0.0

    total_bw = freqs_hz[-1] - freqs_hz[0]
    p_noise = noise_floor_linear * abs(total_bw)

    if p_signal <= 0:
        snr_db = 0.0
    else:
        snr_db = 10.0 * np.log10((p_signal / p_noise) + 1e-12)

    peak_snr_db = np.max(10.0 * np.log10(psd_linear + 1e-18)) - noise_floor_db

    return {
        "snr_db": round(float(snr_db), 2),
        "peak_snr_db": round(float(peak_snr_db), 2),
        "noise_floor_dbm_hz": round(noise_floor_db, 2),
    }
