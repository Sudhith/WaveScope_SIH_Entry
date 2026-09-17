"""
WaveScope Higher-Order Cumulants (HOC) Engine
Computes 2nd, 4th, and 6th-order cumulants for deterministic, physics-based AMC.
"""

import numpy as np
from typing import Dict, Any, Tuple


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
    }


def classify_by_cumulants(cums: Dict[str, Any]) -> Tuple[str, float]:
    """
    Expert heuristic classifier based on theoretical cumulant boundaries.
    Provides fallback certainty even if neural networks fail.
    """
    k42 = cums.get("kappa42", 0.0)
    circ = cums.get("circularity", 0.0)

    # BPSK: kappa42 ≈ -2.0, circularity ≈ 1.0
    if k42 < -1.5 and circ > 0.6:
        conf = min(0.98, max(0.60, 1.0 - abs(k42 - (-2.0))))
        return "BPSK", conf

    # QPSK: kappa42 ≈ -1.0, circularity ≈ 0.0
    if -1.25 <= k42 <= -0.85 and circ < 0.3:
        conf = min(0.95, max(0.60, 1.0 - abs(k42 - (-1.0))))
        return "QPSK", conf

    # 16-QAM: kappa42 ≈ -0.68, circularity ≈ 0.0
    if -0.78 <= k42 <= -0.58 and circ < 0.3:
        conf = min(0.92, max(0.55, 1.0 - abs(k42 - (-0.68))))
        return "16-QAM", conf

    # 64-QAM: kappa42 ≈ -0.619
    if -0.65 <= k42 <= -0.55 and circ < 0.25:
        return "64-QAM", 0.80

    # Continuous Carrier / FM: kappa42 near 0, constant envelope (PAPR ≈ 1.0)
    if abs(k42) < 0.2 and cums.get("papr_linear", 0.0) < 1.4:
        return "FM", 0.88

    # Multi-Carrier / FDM Transponder (e.g. UHF-FO, SATCOM transponder comb):
    # High PAPR (>= 13 dB), near-zero or positive kappa42 (Central Limit Theorem from carrier sum), circularity near zero
    if cums.get("papr_db", 0.0) >= 13.0 and -0.4 <= k42 <= 1.0 and circ < 0.25:
        return "MULTI-CARRIER FDM", 0.85

    return "UNKNOWN", 0.40
