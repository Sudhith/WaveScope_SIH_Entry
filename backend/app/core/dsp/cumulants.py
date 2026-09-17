"""
WaveScope Higher-Order Cumulants (HOC) Engine
Computes 2nd, 4th, and 6th-order cumulants for deterministic, physics-based AMC.
"""

import numpy as np
from typing import Dict, Any, Tuple, Optional


def compute_higher_order_cumulants(x: np.ndarray) -> Dict[str, Any]:
    """
    Extracts higher-order cumulants and circularity metrics.
    For Gaussian noise, cumulants beyond 2nd order are asymptotically zero.
    """
    # Center signal to remove DC bias
    sig = x - np.mean(x)
    n = len(sig)
    if n == 0:
        return {}

    # Second-order moments
    # C20 = E[x^2] (unconjugated, indicates constellation non-circularity)
    c20 = np.mean(sig**2)
    # C21 = E[|x|^2] (total power)
    c21 = np.mean(np.abs(sig)**2)

    # Fourth-order moments
    m40 = np.mean(sig**4)
    m42 = np.mean(np.abs(sig)**4)

    # Fourth-order cumulants (Gaussian noise contributions subtracted)
    # C42 = E[|x|^4] - |C20|^2 - 2*(C21^2)
    c42 = m42 - (np.abs(c20)**2) - 2.0 * (c21**2)
    # C40 = E[x^4] - 3*(C20^2)
    c40 = m40 - 3.0 * (c20**2)

    # Power normalizations (scale-invariant)
    c21_sq = (c21**2) + 1e-12
    kappa42 = float(np.real(c42) / c21_sq)
    kappa40 = float(np.abs(c40) / c21_sq)

    # Circularity: |C20| / C21 (1.0 for BPSK, 0.0 for circular QPSK/QAM)
    circularity = float(np.abs(c20) / (c21 + 1e-12))

    # Peak-to-Average Power Ratio (PAPR)
    papr = float(np.max(np.abs(sig)**2) / (c21 + 1e-12))
    papr_db = 10.0 * np.log10(papr + 1e-12)

    # Kurtosis of envelope
    amp = np.abs(sig)
    kurtosis_amp = float(np.mean((amp - np.mean(amp))**4) / (np.var(amp)**2 + 1e-12))

    # M-th Power spectral line metrics for blind M-ary phase classification
    # BPSK generates a strong line at 2*fc in x^2
    # QPSK / 4-QAM / 16-QAM generate a strong line at 4*fc in x^4
    p2 = sig**2
    fft_p2 = np.abs(np.fft.fftshift(np.fft.fft(p2)))
    p2_peak_ratio = float(np.max(fft_p2) / (np.mean(fft_p2) + 1e-12))

    p4 = sig**4
    fft_p4 = np.abs(np.fft.fftshift(np.fft.fft(p4)))
    p4_peak_ratio = float(np.max(fft_p4) / (np.mean(fft_p4) + 1e-12))

    # Amplitude Coefficient of Variation (sigma_A / mu_A)
    # Distinguishes constant-envelope PSK from multi-amplitude QAM (Hemanth Phase 2C)
    amplitude_cv = float(np.std(amp) / (np.mean(amp) + 1e-12))

    return {
        "c21_power": float(np.real(c21)),
        "c20_mag": float(np.abs(c20)),
        "c42_real": float(np.real(c42)),
        "kappa42": round(kappa42, 4),
        "kappa40": round(kappa40, 4),
        "circularity": round(circularity, 4),
        "papr_linear": round(papr, 3),
        "papr_db": round(papr_db, 2),
        "kurtosis_amp": round(kurtosis_amp, 3),
        "amplitude_cv": round(amplitude_cv, 4),
        "p2_peak_ratio": round(p2_peak_ratio, 2),
        "p4_peak_ratio": round(p4_peak_ratio, 2),
    }


def compute_amplitude_cv_boundary(snr_db: Optional[float] = None) -> float:
    """
    Hemanth XPLORE Phase 2C: Exponential SNR-conditioned boundary for amplitude_cv.
    boundary(SNR) = floor + amplitude * exp(-max(0, SNR) / scale)
    Optimal frozen parameters: floor = 0.285, amplitude = 0.11, scale = 3.0 dB.
    Separates constant-modulus PSK (CV below boundary) from multi-amplitude QAM (CV above boundary).
    """
    effective_snr = snr_db if snr_db is not None else 10.0
    return float(0.285 + 0.11 * np.exp(-max(0.0, effective_snr) / 3.0))


def classify_by_cumulants(
    cums: Dict[str, Any],
    snr_db: Optional[float] = None,
) -> Tuple[str, float]:
    """
    Expert heuristic classifier with SNR-aware cumulant de-biasing,
    M-th power harmonic line detection, and Hemanth XPLORE Phase 2C
    exponential amplitude_cv boundary compensation.
    Accurately classifies modulations even in noisy, low-SNR channels (down to 0 dB).
    """
    k42 = cums.get("kappa42", 0.0)
    circ = cums.get("circularity", 0.0)
    papr_db = cums.get("papr_db", 0.0)
    p2_ratio = cums.get("p2_peak_ratio", 1.0)
    p4_ratio = cums.get("p4_peak_ratio", 1.0)
    amp_cv = cums.get("amplitude_cv", 0.0)

    # Multi-Carrier / FDM Transponder (e.g. UHF-FO, SATCOM transponder comb):
    # High PAPR (>= 13 dB), near-zero or positive kappa42, circularity near zero
    if papr_db >= 13.0 and -0.30 <= k42 <= 0.40 and circ < 0.25:
        return "MULTI-CARRIER FDM", 0.85

    # SNR de-biasing factor for AWGN noise dilution (Swami & Mendel 1997)
    eff_k42 = k42
    if snr_db is not None and -5.0 <= snr_db < 18.0:
        rho = max(0.1, 10.0 ** (snr_db / 10.0))
        snr_factor = ((rho + 1.0) / rho) ** 2
        eff_k42 = k42 * min(4.0, snr_factor)

    # Hemanth XPLORE Phase 2C: Exponential SNR-conditioned boundary for amplitude_cv
    cv_boundary = compute_amplitude_cv_boundary(snr_db)

    # BPSK: kappa42 ≈ -2.0, circularity ≈ 1.0 (or prominent squaring peak at 2*fc)
    if (eff_k42 < -1.4 or p2_ratio >= 4.5) and circ > 0.45:
        conf = min(0.98, max(0.65, 1.0 - abs(eff_k42 - (-2.0))))
        return "BPSK", conf

    # 16-QAM vs QPSK disambiguation via Phase 2C amplitude_cv boundary
    is_multi_amplitude = (amp_cv > cv_boundary)

    # QPSK / 4-QAM: kappa42 ≈ -1.0, circularity ≈ 0.0, single amplitude ring
    if (-1.35 <= eff_k42 <= -0.75 or (p4_ratio >= 4.5 and eff_k42 < -0.35)) and circ < 0.25:
        if is_multi_amplitude and eff_k42 > -0.95:
            return "16-QAM", 0.88
        conf = min(0.95, max(0.65, 1.0 - abs(eff_k42 - (-1.0))))
        return "QPSK", conf

    # 16-QAM: kappa42 ≈ -0.68, circularity ≈ 0.0, multi-amplitude ring
    if (-0.85 <= eff_k42 <= -0.45 or (p4_ratio >= 4.0 and -0.65 <= eff_k42 <= -0.15)) and circ < 0.25:
        if not is_multi_amplitude and eff_k42 < -0.65:
            return "QPSK", 0.85
        conf = min(0.92, max(0.60, 1.0 - abs(eff_k42 - (-0.68))))
        return "16-QAM", conf

    # 64-QAM: kappa42 ≈ -0.619, circularity ≈ 0.0, higher PAPR
    if -0.65 <= eff_k42 <= -0.40 and circ < 0.25 and papr_db > 5.0:
        return "64-QAM", 0.80

    # Continuous Carrier / FM: kappa42 near 0, constant envelope (PAPR ≈ 1.0)
    if abs(k42) < 0.2 and cums.get("papr_linear", 0.0) < 1.4:
        return "FM", 0.88

    # Low-SNR QPSK fallback when 4th power peak is pronounced
    if p4_ratio >= 4.5 and circ < 0.20:
        return "QPSK", 0.80

    return "UNKNOWN", 0.40
