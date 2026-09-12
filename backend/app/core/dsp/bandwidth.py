"""
WaveScope Bandwidth Estimation Module
Implements regulatory ITU-R SM.328 99% Occupied Bandwidth (OBW),
3dB half-power bandwidth, and Carson's rule for FM.
"""

import numpy as np
from typing import Dict, Any, Tuple


def calculate_occupied_bandwidth(
    freqs_hz: np.ndarray, psd_linear: np.ndarray, power_fraction: float = 0.99
) -> Dict[str, float]:
    """
    Computes Occupied Bandwidth (OBW) adhering strictly to ITU-R SM.328.
    Integrates cumulative power to find boundaries containing power_fraction (default 99.0%).
    """
    # Ensure frequencies are monotonically increasing
    sort_idx = np.argsort(freqs_hz)
    f = freqs_hz[sort_idx]
    p = np.maximum(psd_linear[sort_idx], 0.0)

    # Trapezoidal integration for total spectral power
    df = np.diff(f)
    if len(df) == 0:
        return {"obw_hz": 0.0, "f_low_hz": 0.0, "f_high_hz": 0.0}

    # Cumulative power curve
    cum_power = np.cumsum((p[:-1] + p[1:]) * 0.5 * df)
    total_power = cum_power[-1]

    if total_power <= 0:
        return {"obw_hz": 0.0, "f_low_hz": float(f[0]), "f_high_hz": float(f[-1])}

    cum_norm = cum_power / total_power
    tail_prob = (1.0 - power_fraction) / 2.0  # 0.005 for 99%

    # Interpolate exact low and high frequency points
    f_mid = (f[:-1] + f[1:]) * 0.5
    f_low = float(np.interp(tail_prob, cum_norm, f_mid))
    f_high = float(np.interp(1.0 - tail_prob, cum_norm, f_mid))

    obw = max(0.0, f_high - f_low)

    return {
        "obw_hz": round(obw, 2),
        "f_low_hz": round(f_low, 2),
        "f_high_hz": round(f_high, 2),
        "power_fraction": power_fraction,
    }


def calculate_ndb_bandwidth(
    freqs_hz: np.ndarray, psd_db: np.ndarray, drop_db: float = 3.0
) -> Dict[str, float]:
    """
    Computes n-dB bandwidth (e.g. 3dB half-power or 6dB bandwidth).
    """
    peak_val = np.max(psd_db)
    threshold = peak_val - drop_db

    above = psd_db >= threshold
    if not np.any(above):
        return {"bandwidth_hz": 0.0, "f_low_hz": 0.0, "f_high_hz": 0.0}

    indices = np.where(above)[0]
    f_low = float(freqs_hz[indices[0]])
    f_high = float(freqs_hz[indices[-1]])
    bw = max(0.0, f_high - f_low)

    return {
        f"bw_{int(drop_db)}db_hz": round(bw, 2),
        "f_low_hz": round(f_low, 2),
        "f_high_hz": round(f_high, 2),
        "peak_db": round(float(peak_val), 2),
    }


def validate_carsons_rule(freq_dev_hz: float, max_audio_freq_hz: float) -> float:
    """
    Carson's Rule for FM: BW = 2 * (Delta_f + f_m)
    Approximates 98% of power for frequency modulated transmissions.
    """
    return 2.0 * (abs(freq_dev_hz) + abs(max_audio_freq_hz))
