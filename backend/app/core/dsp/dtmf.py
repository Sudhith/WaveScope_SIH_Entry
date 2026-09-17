"""
WaveScope DTMF Detection Engine
Implements the Goertzel algorithm and ITU-T Q.23 twist checking.
"""

import numpy as np
from typing import List, Dict, Any, Optional


ROW_FREQS = [697, 770, 852, 941]
COL_FREQS = [1209, 1336, 1477, 1633]

DTMF_MATRIX = {
    (697, 1209): "1", (697, 1336): "2", (697, 1477): "3", (697, 1633): "A",
    (770, 1209): "4", (770, 1336): "5", (770, 1477): "6", (770, 1633): "B",
    (852, 1209): "7", (852, 1336): "8", (852, 1477): "9", (852, 1633): "C",
    (941, 1209): "*", (941, 1336): "0", (941, 1477): "#", (941, 1633): "D",
}


def goertzel_magnitude(samples: np.ndarray, target_freq: float, sample_rate: float) -> float:
    """
    Computes spectral energy at target_freq via second-order IIR Goertzel filter.
    Operates in O(N) real multiplications without full FFT allocations.
    """
    n = len(samples)
    if n == 0:
        return 0.0

    k = int(0.5 + (n * target_freq / sample_rate))
    omega = (2.0 * np.pi * k) / n
    coeff = 2.0 * np.cos(omega)

    s_prev1 = 0.0
    s_prev2 = 0.0

    for x in samples:
        s = x + coeff * s_prev1 - s_prev2
        s_prev2 = s_prev1
        s_prev1 = s

    # Final energy formula
    power = (s_prev1**2) + (s_prev2**2) - (coeff * s_prev1 * s_prev2)
    return float(power / (n * n / 4.0))


def decode_dtmf_frame(frame: np.ndarray, sample_rate: float, threshold: float = 1e-2) -> Optional[Dict[str, Any]]:
    """
    Detects single DTMF digit within a frame and verifies ITU-T Q.23 twist parameters.
    """
    row_powers = {f: goertzel_magnitude(frame, f, sample_rate) for f in ROW_FREQS}
    col_powers = {f: goertzel_magnitude(frame, f, sample_rate) for f in COL_FREQS}

    best_row = max(row_powers, key=row_powers.get)
    best_col = max(col_powers, key=col_powers.get)

    p_row = row_powers[best_row]
    p_col = col_powers[best_col]

    if p_row < threshold or p_col < threshold:
        return None

    # Twist in dB = 10 * log10(P_col / P_row)
    # ITU-T Q.23 standard limits: -8 dB (reverse twist) to +4 dB (forward twist)
    twist_db = 10.0 * np.log10(p_col / (p_row + 1e-12))
    if not (-8.0 <= twist_db <= 4.0):
        return None

    digit = DTMF_MATRIX.get((best_row, best_col))
    if digit:
        return {
            "digit": digit,
            "row_freq": best_row,
            "col_freq": best_col,
            "twist_db": round(twist_db, 2),
            "power": round(float(p_row + p_col), 4),
        }
    return None


def detect_dtmf_sequence(
    audio_samples: np.ndarray,
    sample_rate: float,
    frame_ms: float = 40.0,
    hop_ms: float = 20.0,
) -> List[Dict[str, Any]]:
    """
    Slides over audio to identify sequence of dialed DTMF digits with timestamps.
    """
    frame_len = int(sample_rate * (frame_ms / 1000.0))
    hop_len = int(sample_rate * (hop_ms / 1000.0))
    total = len(audio_samples)

    digits = []
    last_digit = None

    for offset in range(0, total - frame_len, hop_len):
        chunk = audio_samples[offset : offset + frame_len]
        res = decode_dtmf_frame(chunk, sample_rate)
        
        current_digit = res["digit"] if res else None
        timestamp_s = round(offset / sample_rate, 3)

        if current_digit and current_digit != last_digit:
            res["time_s"] = timestamp_s
            digits.append(res)
            
        last_digit = current_digit

    return digits
