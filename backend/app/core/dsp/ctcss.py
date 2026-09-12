"""
WaveScope CTCSS (Continuous Tone-Coded Squelch System) Detector
Identifies subaudible radio tones (67.0 to 254.1 Hz) used in private line communications.
"""

import numpy as np
from scipy.signal import butter, sosfilt
from typing import Dict, Any, Optional
from .dtmf import goertzel_magnitude


# 38 Standard EIA CTCSS Tones (Hz)
STANDARD_CTCSS_TONES = [
    67.0, 71.9, 74.4, 77.0, 79.7, 82.5, 85.4, 88.5, 91.5, 94.8,
    97.4, 100.0, 103.5, 107.2, 110.9, 114.8, 118.8, 123.0, 127.3,
    131.8, 136.5, 141.3, 146.2, 151.4, 156.7, 162.2, 167.9, 173.8,
    179.9, 186.2, 192.8, 203.5, 210.7, 218.1, 225.7, 233.6, 241.8, 250.3
]


def detect_ctcss_tone(
    audio_samples: np.ndarray,
    sample_rate: float,
    threshold: float = 1e-4,
    analysis_duration_s: float = 1.0,
) -> Dict[str, Any]:
    """
    Applies low-pass filtering (<300 Hz) and executes Goertzel analysis across
    all 38 standard CTCSS frequencies.
    """
    n_samples = min(len(audio_samples), int(sample_rate * analysis_duration_s))
    if n_samples < 500:
        return {"detected": False}

    chunk = audio_samples[:n_samples]

    # Low-pass filter to isolate subaudible tones below human speech
    cutoff = min(300.0, sample_rate * 0.45)
    sos = butter(4, cutoff, btype="low", fs=sample_rate, output="sos")
    filtered = sosfilt(sos, chunk)

    powers = {
        tone: goertzel_magnitude(filtered, tone, sample_rate)
        for tone in STANDARD_CTCSS_TONES
    }

    best_tone = max(powers, key=powers.get)
    max_power = powers[best_tone]

    # Check power of the second best tone to verify uniqueness (avoid broadband noise triggering)
    sorted_powers = sorted(powers.values(), reverse=True)
    snr_tone = max_power / (sorted_powers[1] + 1e-12)

    if max_power > threshold and snr_tone > 2.0:
        return {
            "detected": True,
            "tone_hz": best_tone,
            "power": round(float(max_power), 5),
            "snr_ratio": round(float(snr_tone), 2),
        }

    return {"detected": False}
