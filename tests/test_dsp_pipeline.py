"""
WaveScope Test Suite
Validates DSP mathematical rigor, cumulants, DTMF Goertzel detection, and IQ streaming.
"""

import sys
import os
import numpy as np
from pathlib import Path

# Add backend and root to path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from app.core.dsp.spectral import compute_power_metrics, compute_welch_psd
from app.core.dsp.bandwidth import calculate_occupied_bandwidth
from app.core.dsp.cumulants import compute_higher_order_cumulants, classify_by_cumulants
from app.core.dsp.dtmf import detect_dtmf_sequence
from dataset_tools.synthetic_generator import SyntheticSignalGenerator


def test_bpsk_cumulants():
    """Verify that BPSK has theoretical normalized cumulant kappa42 near -2.0 and circularity near 1.0."""
    gen = SyntheticSignalGenerator(sample_rate=1000000.0)
    sig, meta = gen.generate_bpsk(num_symbols=3000, snr_db=30.0)

    cums = compute_higher_order_cumulants(sig)
    k42 = cums["kappa42"]
    circ = cums["circularity"]

    # Theoretical kappa42 is -2.0, circularity is 1.0
    assert -2.2 <= k42 <= -1.7, f"Expected kappa42 near -2.0, got {k42}"
    assert circ > 0.8, f"Expected circularity > 0.8, got {circ}"

    mod, conf = classify_by_cumulants(cums)
    assert mod == "BPSK"
    assert conf >= 0.70


def test_qpsk_cumulants():
    """Verify that QPSK has theoretical normalized cumulant kappa42 near -1.0 and circularity near 0.0."""
    gen = SyntheticSignalGenerator(sample_rate=1000000.0)
    sig, meta = gen.generate_qpsk(num_symbols=3000, snr_db=30.0)

    cums = compute_higher_order_cumulants(sig)
    k42 = cums["kappa42"]
    circ = cums["circularity"]

    assert -1.2 <= k42 <= -0.8, f"Expected kappa42 near -1.0, got {k42}"
    assert circ < 0.2, f"Expected circularity < 0.2, got {circ}"

    mod, conf = classify_by_cumulants(cums)
    assert mod == "QPSK"


def test_dtmf_detection():
    """Verify that Goertzel algorithm detects dialed DTMF sequences accurately."""
    dialed = "159D"
    audio, meta = SyntheticSignalGenerator.generate_dtmf_wav(
        digits=dialed, tone_duration_s=0.08, silence_duration_s=0.04, sample_rate=8000
    )

    detected = detect_dtmf_sequence(audio, sample_rate=8000)
    detected_str = "".join(d["digit"] for d in detected)

    assert detected_str == dialed, f"Expected {dialed}, got {detected_str}"


def test_welch_psd_peak():
    """Verify that Welch's PSD accurately detects carrier frequency offset."""
    fs = 1000000.0
    t = np.arange(10000) / fs
    target_freq = 50000.0  # Tone at 50 kHz
    tone = np.exp(1j * 2.0 * np.pi * target_freq * t).astype(np.complex64)

    freqs, psd_db, metrics = compute_welch_psd(tone, fs, nperseg=1024)
    peak_f = metrics["peak_freq_hz"]

    # Resolution is fs / 1024 ≈ 976 Hz -> peak should be within 1 kHz
    assert abs(peak_f - target_freq) <= (fs / 1024), f"Peak frequency error: {peak_f}"


def test_occupied_bandwidth():
    """Verify that ITU-R SM.328 99% OBW integrates correctly."""
    fs = 1000000.0
    gen = SyntheticSignalGenerator(sample_rate=fs)
    sig, meta = gen.generate_bpsk(num_symbols=2000, sps=10, snr_db=25.0)

    freqs, psd_db, _ = compute_welch_psd(sig, fs, nperseg=1024)
    psd_lin = 10.0 ** (psd_db / 10.0)

    obw = calculate_occupied_bandwidth(freqs, psd_lin, power_fraction=0.99)
    assert obw["obw_hz"] > 0
    assert obw["f_high_hz"] > obw["f_low_hz"]
