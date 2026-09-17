"""
Unit Tests for WaveScope Interleaver Detector and Equalizer Enhancements
Validates Phase 2C cumulants, Phase 3D.3 MMSE Equalizer, and Phase 3D.6 Interleaver Detector.
"""

import pytest
import numpy as np
from backend.app.core.dsp.interleaver_detector import (
    compute_bit_autocorrelation,
    detect_interleaving,
    deinterleave_block,
)
from backend.app.core.dsp.demodulator import mmse_equalize_t1, demodulate
from backend.app.core.dsp.cumulants import compute_higher_order_cumulants, classify_by_cumulants
from backend.app.core.dsp.iq_analyzer import analyze_iq_signal


def test_interleaver_insufficient_bits():
    """Short or empty bitstreams must return NOT_DETECTED without error."""
    res_none = detect_interleaving(None)
    assert res_none["status"] == "NOT_DETECTED"
    assert res_none["deinterleaved_available"] is False

    short_bits = np.array([1, 0, 1, 1], dtype=np.uint8)
    res_short = detect_interleaving(short_bits)
    assert res_short["status"] == "NOT_DETECTED"
    assert "Insufficient bit count" in res_short["refusal_reason"]


def test_interleaver_refusal_contract_on_iid():
    """
    Hemanth XPLORE Phase 3D.6: On uniform i.i.d. high-entropy bits, the system
    must return INSUFFICIENT_EVIDENCE rather than hallucinating an interleaver.
    """
    rng = np.random.default_rng(42)
    random_bits = rng.integers(0, 2, size=1000, dtype=np.uint8)
    res = detect_interleaving(random_bits, shannon_entropy=7.95)
    assert res["status"] == "INSUFFICIENT_EVIDENCE"
    assert "Information-theoretically impossible" in res["refusal_reason"]


def test_block_deinterleave_roundtrip():
    """
    Validates that deinterleave_block properly reconstructs a known matrix permutation.
    """
    rows, cols = 4, 8
    block_size = rows * cols
    original_bits = np.random.default_rng(123).integers(0, 2, size=block_size * 3, dtype=np.uint8)

    # Interleave: write row-by-row, read col-by-col
    interleaved_list = []
    for b in range(3):
        block = original_bits[b * block_size : (b + 1) * block_size]
        matrix = block.reshape((rows, cols))
        interleaved_list.extend(matrix.T.flatten())
    interleaved_bits = np.array(interleaved_list, dtype=np.uint8)

    # Deinterleave
    recovered = deinterleave_block(interleaved_bits, rows=rows, cols=cols)
    np.testing.assert_array_equal(original_bits, recovered)


def test_interleaver_block_detection():
    """
    Validates periodic correlation detection on structured block-interleaved data.
    """
    # Create structured pattern with frame periodicity of 16 bits
    rng = np.random.default_rng(42)
    raw = rng.integers(0, 2, size=(200, 16), dtype=np.uint8)
    raw[:, 0] = 1
    raw[:, 1] = 0
    raw[:, 2] = 1
    pattern = raw.flatten()
    res = detect_interleaving(pattern, shannon_entropy=4.0)
    assert res["status"] in ["DETECTED", "AMBIGUOUS"]
    assert res["family"] == "BLOCK"
    assert res["deinterleaved_available"] is True


def test_mmse_equalizer_t1():
    """
    Validates that the Symbol-Spaced Linear MMSE Equalizer executes and preserves power.
    """
    rng = np.random.default_rng(42)
    symbols = rng.choice([-1.0 + 0j, 1.0 + 0j], size=100).astype(np.complex64)
    # Add multipath ISI: y[n] = s[n] + 0.3 s[n-1]
    isi_symbols = np.convolve(symbols, [1.0, 0.3], mode="same")
    equalized = mmse_equalize_t1(isi_symbols, noise_var=0.01, num_taps=5)

    assert len(equalized) == len(isi_symbols)
    # Energy should remain stable
    assert np.isclose(np.mean(np.abs(equalized)**2), np.mean(np.abs(isi_symbols)**2), rtol=0.3)


def test_cumulants_phase2c_amplitude_cv():
    """
    Validates Phase 2C amplitude_cv computation and boundary classifier.
    """
    # Constant modulus BPSK should have very low amplitude_cv
    t = np.linspace(0, 1, 1000)
    bpsk_iq = np.sign(np.sin(2 * np.pi * 10 * t)).astype(np.complex64)
    cums_bpsk = compute_higher_order_cumulants(bpsk_iq)
    assert "amplitude_cv" in cums_bpsk
    assert cums_bpsk["amplitude_cv"] < 0.20

    mod, conf = classify_by_cumulants(cums_bpsk, snr_db=20.0)
    assert mod == "BPSK"


def test_iq_analyzer_pipeline_interleaving_integration():
    """
    Validates that analyze_iq_signal populates interleaving results in summary and top-level.
    """
    sample_rate = 100_000.0
    t = np.arange(2000) / sample_rate
    # Simple BPSK
    bpsk_iq = np.exp(1j * (2 * np.pi * 5000 * t + np.pi * np.random.default_rng(42).integers(0, 2, size=len(t))))
    result = analyze_iq_signal(bpsk_iq, sample_rate=sample_rate, center_freq_hz=100e6)

    assert "interleaving" in result
    assert "interleaving_status" in result["summary"]
    assert "interleaving_family" in result["summary"]
    assert result["interleaving"]["status"] in [
        "DETECTED", "AMBIGUOUS", "INSUFFICIENT_EVIDENCE", "NOT_DETECTED"
    ]
