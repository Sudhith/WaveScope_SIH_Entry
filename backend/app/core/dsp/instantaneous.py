"""
WaveScope Instantaneous Parameter Extractor
Extracts Instantaneous Amplitude, Phase, Frequency, and Carrier Frequency Offset (CFO).
Provides analytic signal generation via Hilbert transform for real audio signals.
"""

import numpy as np
from scipy.signal import hilbert
from typing import Dict, Any, Tuple


def extract_instantaneous_parameters(
    signal: np.ndarray, sample_rate: float
) -> Dict[str, Any]:
    """
    Computes instantaneous amplitude, unwrapped phase, and instantaneous frequency.
    Works directly with complex IQ or transforms real-valued audio via Hilbert.
    """
    # If real audio, construct the analytic signal
    if np.isrealobj(signal):
        analytic = hilbert(signal)
    else:
        analytic = signal

    # 1. Instantaneous Amplitude (Envelope)
    amp = np.abs(analytic)

    # 2. Instantaneous Phase (Unwrapped to eliminate 2pi phase wrap discontinuities)
    phase = np.unwrap(np.angle(analytic))

    # 3. Instantaneous Frequency: f_inst(t) = (1 / 2pi) * d(phi)/dt
    # Difference yields radians/sample -> multiply by (sample_rate / 2pi) to get Hz
    freq = np.diff(phase) * (sample_rate / (2.0 * np.pi))

    # Carrier Frequency Offset (CFO) is the mean instantaneous frequency offset
    cfo_hz = float(np.mean(freq))

    # Normalized amplitude statistics
    amp_norm = amp / (np.mean(amp) + 1e-12)

    return {
        "cfo_hz": round(cfo_hz, 2),
        "amp_mean": float(np.mean(amp)),
        "amp_std": float(np.std(amp)),
        "amp_max": float(np.max(amp)),
        "sigma_aa": float(np.var(amp_norm)),  # Normalized amplitude variance
        "freq_mean_hz": round(float(np.mean(freq)), 2),
        "freq_std_hz": round(float(np.std(freq)), 2),
        "freq_deviation_hz": round(float(np.percentile(np.abs(freq - cfo_hz), 95)), 2),
        "phase_var": float(np.var(phase)),
    }


def correct_carrier_offset(
    iq_samples: np.ndarray, cfo_hz: float, sample_rate: float
) -> np.ndarray:
    """
    De-rotates the IQ stream by removing the estimated Carrier Frequency Offset.
    Stops the constellation diagram from spinning.
    """
    t = np.arange(len(iq_samples)) / sample_rate
    rotator = np.exp(-1j * 2.0 * np.pi * cfo_hz * t).astype(np.complex64)
    return iq_samples * rotator
