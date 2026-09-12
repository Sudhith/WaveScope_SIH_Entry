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

    # 3. Instantaneous Frequency
    freq = np.diff(phase) * (sample_rate / (2.0 * np.pi)) if len(phase) > 1 else np.zeros(1)

    # 4. Robust Carrier Frequency Offset (CFO) Estimation
    # Squaring (for BPSK/carrier) and 4th power (for QPSK/QAM) removes data modulation
    # and exposes discrete spectral lines at M * CFO.
    n_pts = min(len(analytic), 65536)
    sub = analytic[:n_pts]
    
    # Check 2nd power (squaring)
    sq2 = sub ** 2
    fft_sq2 = np.abs(np.fft.fftshift(np.fft.fft(sq2)))
    freqs2 = np.fft.fftshift(np.fft.fftfreq(n_pts, d=1.0 / sample_rate))
    peak2_idx = np.argmax(fft_sq2)
    cfo2_hz = float(freqs2[peak2_idx] / 2.0)
    p2_peak = fft_sq2[peak2_idx] / (np.median(fft_sq2) + 1e-12)

    # Check 4th power
    sq4 = sub ** 4
    fft_sq4 = np.abs(np.fft.fftshift(np.fft.fft(sq4)))
    freqs4 = np.fft.fftshift(np.fft.fftfreq(n_pts, d=1.0 / sample_rate))
    peak4_idx = np.argmax(fft_sq4)
    cfo4_hz = float(freqs4[peak4_idx] / 4.0)
    p4_peak = fft_sq4[peak4_idx] / (np.median(fft_sq4) + 1e-12)

    # Select candidate with strongest spectral peak above noise floor
    if p2_peak > 5.0 and p2_peak >= p4_peak:
        cfo_hz = cfo2_hz
    elif p4_peak > 5.0:
        cfo_hz = cfo4_hz
    else:
        # Fallback to median instantaneous frequency for continuous FM/unmodulated carriers
        cfo_hz = float(np.median(freq)) if len(freq) > 0 else 0.0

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
