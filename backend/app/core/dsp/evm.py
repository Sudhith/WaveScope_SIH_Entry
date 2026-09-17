"""
WaveScope Actual EVM Measurement Module
Error Vector Magnitude against the ideal BPSK / QPSK constellation after
symbol-timing sampling and power normalization. Extracted from iq_analyzer.py
so the master pipeline stays a pure coordinator.
"""

import numpy as np
from typing import Dict, Any, Optional


def measure_evm(
    corrected_iq: np.ndarray,
    pred_mod: str,
    hard_bits: Optional[np.ndarray],
    estimated_sps: Optional[float],
) -> Dict[str, Any]:
    """
    EVM% = RMS(error vector) / RMS(ideal symbol) * 100, measured at symbol
    centers against the ideal constellation implied by the hard decisions.

    BPSK ideal: (+-1, 0) | QPSK ideal: (+-1 +-1j)/sqrt(2), Gray-coded
    I-axis = bit0, Q-axis = bit1 (matches demodulator._slice_qpsk).

    Best-effort by contract: any inconsistency (unsupported modulation,
    short stream) returns method='not_computed' and never raises.
    """
    evm_pct = None
    evm_db = None
    method = "not_computed"

    try:
        mod_upper = (pred_mod or "").upper()
        sps_int = max(1, int(round(estimated_sps or 1)))
        offset = sps_int // 2
        indices = offset + np.arange(len(corrected_iq) // sps_int) * sps_int
        valid_idx = indices[indices < len(corrected_iq)]
        sampled_syms = corrected_iq[valid_idx]
        avg_pwr = float(np.mean(np.abs(sampled_syms) ** 2)) + 1e-12
        sampled_norm = sampled_syms / np.sqrt(avg_pwr)

        if "BPSK" in mod_upper and hard_bits is not None and len(hard_bits) > 0:
            n_sym = min(len(hard_bits), len(sampled_norm))
            ideal = (2.0 * hard_bits[:n_sym].astype(np.float32) - 1.0) + 0j
            err = sampled_norm[:n_sym] - ideal
            evm_pct = float(
                np.sqrt(np.mean(np.abs(err) ** 2)) / np.sqrt(np.mean(np.abs(ideal) ** 2)) * 100.0
            )
            evm_db = float(20.0 * np.log10(evm_pct / 100.0 + 1e-12))
            method = "BPSK ideal constellation distance"

        elif "QPSK" in mod_upper and hard_bits is not None and len(hard_bits) >= 2:
            n_sym = min(len(hard_bits) // 2, len(sampled_norm))
            i_ideal = (2.0 * hard_bits[: n_sym * 2 : 2].astype(np.float32) - 1.0) / np.sqrt(2)
            q_ideal = (2.0 * hard_bits[1 : n_sym * 2 : 2].astype(np.float32) - 1.0) / np.sqrt(2)
            ideal = i_ideal + 1j * q_ideal
            err = sampled_norm[:n_sym] - ideal
            evm_pct = float(
                np.sqrt(np.mean(np.abs(err) ** 2)) / np.sqrt(np.mean(np.abs(ideal) ** 2)) * 100.0
            )
            evm_db = float(20.0 * np.log10(evm_pct / 100.0 + 1e-12))
            method = "QPSK ideal constellation distance"
    except Exception:
        pass  # EVM is best-effort; never crash the pipeline

    return {
        "evm_pct": round(evm_pct, 2) if evm_pct is not None else None,
        "evm_db": round(evm_db, 2) if evm_db is not None else None,
        "method": method if evm_pct is not None else "not_computed",
    }
