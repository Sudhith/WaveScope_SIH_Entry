"""
Unit Tests for Phase 2C Amplitude CV and Exponential Boundary Classifier
Validates Hemanth XPLORE Phase 2C breakthroughs for QPSK vs 16-QAM disambiguation.
"""

import pytest
import numpy as np
from backend.app.core.dsp.cumulants import (
    compute_higher_order_cumulants,
    compute_amplitude_cv_boundary,
    classify_by_cumulants,
)


def test_amplitude_cv_calculation():
    """
    Constant-envelope PSK should have near-zero amplitude_cv (std/mean ≈ 0).
    Multi-amplitude QAM should have substantially higher amplitude_cv.
    """
    n_samples = 2000
    # Pure constant-envelope signal (e.g. ideal BPSK/QPSK)
    phases = np.random.default_rng(42).choice([0, np.pi/2, np.pi, 3*np.pi/2], size=n_samples)
    const_env_iq = np.exp(1j * phases).astype(np.complex64)
    cums_const = compute_higher_order_cumulants(const_env_iq)

    assert "amplitude_cv" in cums_const
    assert cums_const["amplitude_cv"] < 0.05

    # 16-QAM constellation: 3 distinct amplitude rings (sqrt(2), sqrt(10), sqrt(18))
    qam16_grid = [-3, -1, 1, 3]
    i_symbols = np.random.default_rng(42).choice(qam16_grid, size=n_samples)
    q_symbols = np.random.default_rng(43).choice(qam16_grid, size=n_samples)
    qam16_iq = (i_symbols + 1j * q_symbols).astype(np.complex64)
    cums_qam16 = compute_higher_order_cumulants(qam16_iq)

    assert cums_qam16["amplitude_cv"] > 0.30
    assert cums_qam16["amplitude_cv"] > cums_const["amplitude_cv"]


def test_exponential_boundary_scaling():
    """
    Validates that the Phase 2C boundary(SNR) obeys:
    boundary(SNR) = 0.285 + 0.11 * exp(-max(0, SNR) / 3.0)
    Boundary must monotonically decrease with increasing SNR.
    """
    b_0db = compute_amplitude_cv_boundary(0.0)
    b_5db = compute_amplitude_cv_boundary(5.0)
    b_10db = compute_amplitude_cv_boundary(10.0)
    b_20db = compute_amplitude_cv_boundary(20.0)

    # At 0 dB: 0.285 + 0.11 * 1.0 = 0.395
    assert np.isclose(b_0db, 0.395, atol=1e-3)

    # At 5 dB: 0.285 + 0.11 * exp(-5/3) ≈ 0.285 + 0.11 * 0.1888 = 0.3057
    assert 0.300 < b_5db < 0.315

    # At 20 dB: asymptotically approaches floor of 0.285
    assert np.isclose(b_20db, 0.285, atol=1e-3)

    # Monotonic decay
    assert b_0db > b_5db > b_10db > b_20db


def test_qpsk_vs_16qam_separation_at_low_snr():
    """
    Validates disambiguation in the ambiguous kappa42 region where QPSK and 16-QAM overlap.
    """
    # Synthetic cumulant features with ambiguous kappa42 (-0.78)
    ambiguous_cums_qpsk = {
        "kappa42": -0.78,
        "circularity": 0.05,
        "papr_db": 3.2,
        "p2_peak_ratio": 1.1,
        "p4_peak_ratio": 2.5,
        "amplitude_cv": 0.22,  # Single-ring QPSK with noise
    }

    ambiguous_cums_16qam = {
        "kappa42": -0.78,
        "circularity": 0.05,
        "papr_db": 4.5,
        "p2_peak_ratio": 1.1,
        "p4_peak_ratio": 2.5,
        "amplitude_cv": 0.36,  # Multi-ring 16-QAM
    }

    # At 10 dB SNR
    mod_qpsk, conf_qpsk = classify_by_cumulants(ambiguous_cums_qpsk, snr_db=10.0)
    mod_16qam, conf_16qam = classify_by_cumulants(ambiguous_cums_16qam, snr_db=10.0)

    assert mod_qpsk == "QPSK"
    assert mod_16qam == "16-QAM"
