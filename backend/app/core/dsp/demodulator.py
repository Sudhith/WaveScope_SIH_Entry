"""
WaveScope Real Demodulator - BPSK / QPSK Symbol Slicer
Closes the critical pipeline gap identified in CLAUDE VERIFICATION Sec 3.

Produces hard-decision bits AND soft Log-Likelihood Ratios (LLRs) so that
downstream blind FEC identification (fec_identifier.py) has real bitstreams
to work on - not synthetic data where we already know the answer.

Supported modulations:
  BPSK  : 1 bit/symbol, real-axis slicing
  QPSK  : 2 bits/symbol, I/Q axis slicing
  FM    : routes to instantaneous frequency demodulation (already done upstream)
  All others : UNSUPPORTED flag - no crash, graceful None return

Design constraints:
  Zero external ML dependencies (numpy only)
  Works on CFO-corrected IQ (from iq_analyzer.py)
  Noise variance estimated from signal statistics
  Less than 1ms on 200k samples at 2 MS/s
"""

import numpy as np
from typing import Optional, Tuple, Dict, Any


def estimate_samples_per_symbol(
    iq_samples: np.ndarray,
    sample_rate: float,
    baud_rate_hint: Optional[float] = None,
    search_range: Tuple[int, int] = (2, 64),
) -> float:
    """
    Estimates samples-per-symbol (sps).

    Strategy (in order of preference):
    1. If baud_rate_hint is provided: use sample_rate / baud_rate_hint directly.
    2. Transition difference envelope autocorrelation: detects symbol boundaries
       for both rectangular NRZ and pulse-shaped PSK/QAM.
       Uses fundamental period extraction to prevent harmonic doubling (e.g. 16 instead of 8).
    3. Power envelope autocorrelation fallback.
    """
    # Method 1: Use hint directly (preferred)
    if baud_rate_hint is not None and baud_rate_hint > 0:
        return float(sample_rate / baud_rate_hint)

    min_sps, max_sps = search_range

    # Method 2: Non-linear transition envelope
    diff_env = np.abs(np.diff(iq_samples))
    sub = diff_env[: min(len(diff_env), 8192)]
    sub = sub - np.mean(sub)
    if np.std(sub) > 1e-6:
        fft_sub = np.fft.fft(sub, n=2 * len(sub))
        acf = np.real(np.fft.ifft(np.abs(fft_sub) ** 2))[: len(sub)]
        acf = acf / (acf[0] + 1e-12)

        # Find local peaks above threshold to extract fundamental period
        peaks = []
        for lag in range(min_sps + 1, min(max_sps, len(acf) - 2)):
            if acf[lag] > 0.10 and acf[lag] >= acf[lag - 1] and acf[lag] >= acf[lag + 1]:
                peaks.append((lag, acf[lag]))

        if peaks:
            peaks.sort(key=lambda x: x[1], reverse=True)
            best_lag = peaks[0][0]
            # Check for fundamental sub-harmonic (e.g. lag 8 when lag 16 is highest)
            for p_lag, p_val in peaks:
                if p_lag < best_lag and (best_lag % p_lag == 0) and p_val > 0.55 * peaks[0][1]:
                    best_lag = p_lag
            return float(best_lag)

    # Method 3: Power envelope fallback
    power_env = np.abs(iq_samples) ** 2
    sub_p = power_env[: min(len(power_env), 8192)]
    sub_p = sub_p - np.mean(sub_p)
    if np.std(sub_p) > 1e-6:
        fft_sub = np.fft.fft(sub_p, n=2 * len(sub_p))
        acf = np.real(np.fft.ifft(np.abs(fft_sub) ** 2))[: len(sub_p)]
        acf = acf / (acf[0] + 1e-12)
        window = acf[min_sps : min(max_sps, len(acf) - 1) + 1]
        if len(window) > 0:
            return float(int(np.argmax(window)) + min_sps)

    return float((min_sps + max_sps) // 2)



def _estimate_noise_variance(iq_samples: np.ndarray) -> float:
    """
    Estimates noise variance from the quietest 25% of samples.
    No out-of-band reference needed.
    """
    envelope = np.abs(iq_samples)
    threshold = np.percentile(envelope, 25)
    noise_samples = iq_samples[envelope <= threshold]
    if len(noise_samples) < 10:
        return float(np.var(iq_samples) * 0.1)
    return float(np.var(noise_samples))


def mmse_equalize_t1(
    symbols: np.ndarray,
    noise_var: Optional[float] = None,
    num_taps: int = 5,
    snr_db: Optional[float] = None,
) -> np.ndarray:
    """
    Hemanth XPLORE Phase 3D.3 Symbol-Spaced (T/1) Linear MMSE Equalizer.
    Mitigates multipath Inter-Symbol Interference (ISI) without the catastrophic
    106 dB noise amplification that occurs on oversampled (T/2) grids.
    Accepts either noise_var or snr_db (or both).
    """
    if len(symbols) < num_taps * 4:
        return symbols

    pwr = float(np.mean(np.abs(symbols) ** 2) + 1e-12)
    s_norm = symbols / np.sqrt(pwr)
    L = num_taps
    center = L // 2
    N = len(s_norm) - L + 1
    if N <= L:
        return symbols

    X = np.empty((L, N), dtype=np.complex64)
    for i in range(L):
        X[i] = s_norm[i : i + N]

    Rxx = (X @ np.conj(X).T) / N
    if snr_db is not None:
        reg = max(1e-4, 1.0 / (10.0 ** (snr_db / 10.0) + 1e-12))
    elif noise_var is not None:
        reg = max(1e-4, float(noise_var / pwr))
    else:
        reg = 1e-3
    Rxx += reg * np.eye(L, dtype=np.complex64)

    r_xd = np.zeros(L, dtype=np.complex64)
    r_xd[center] = 1.0

    try:
        w = np.linalg.solve(Rxx, r_xd)
        eq_s = np.convolve(s_norm, w, mode="same")
        return eq_s * np.sqrt(pwr)
    except Exception:
        return symbols


def _slice_bpsk(
    corrected_iq: np.ndarray,
    sps: float,
    noise_var: float,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    BPSK symbol slicer: real-axis hard decisions + soft LLRs.
    LLR = 2 * Re(sample) / sigma^2
    Positive LLR = likely bit 1, negative = likely bit 0.
    """
    sps_int = max(1, int(round(sps)))
    offset = sps_int // 2
    indices = offset + np.arange(len(corrected_iq) // sps_int) * sps_int
    valid = indices[indices < len(corrected_iq)]
    sampled = corrected_iq[valid]
    if len(sampled) >= 20:
        sampled = mmse_equalize_t1(sampled, noise_var)
    real_part = np.real(sampled)
    hard_bits = (real_part > 0).astype(np.uint8)
    sigma2 = max(noise_var, 1e-9)
    soft_llrs = (2.0 * real_part / sigma2).astype(np.float32)
    return hard_bits, soft_llrs


def _slice_qpsk(
    corrected_iq: np.ndarray,
    sps: float,
    noise_var: float,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    QPSK symbol slicer: slice I and Q axes independently.
    Gray-coded: I-axis = bit0, Q-axis = bit1.
    Output: interleaved [I0, Q0, I1, Q1, ...] bits and LLRs.
    """
    sps_int = max(1, int(round(sps)))
    offset = sps_int // 2
    indices = offset + np.arange(len(corrected_iq) // sps_int) * sps_int
    valid = indices[indices < len(corrected_iq)]
    sampled = corrected_iq[valid]
    if len(sampled) >= 20:
        sampled = mmse_equalize_t1(sampled, noise_var)
    avg_pwr = np.mean(np.abs(sampled) ** 2) + 1e-12
    sampled_norm = sampled / np.sqrt(avg_pwr)
    i_part = np.real(sampled_norm)
    q_part = np.imag(sampled_norm)
    i_bits = (i_part > 0).astype(np.uint8)
    q_bits = (q_part > 0).astype(np.uint8)
    hard_bits = np.empty(2 * len(valid), dtype=np.uint8)
    hard_bits[0::2] = i_bits
    hard_bits[1::2] = q_bits
    sigma2 = max(noise_var / avg_pwr, 1e-9)
    llr_i = (2.0 * i_part / sigma2).astype(np.float32)
    llr_q = (2.0 * q_part / sigma2).astype(np.float32)
    soft_llrs = np.empty(2 * len(valid), dtype=np.float32)
    soft_llrs[0::2] = llr_i
    soft_llrs[1::2] = llr_q
    return hard_bits, soft_llrs


def _error_fallback(method: str, sps: float, baud: float, error: str) -> Dict[str, Any]:
    """Returns a safe error dict when slicing fails unexpectedly."""
    return {
        "hard_bits": None,
        "soft_llrs": None,
        "estimated_sps": round(sps, 2),
        "estimated_baud_hz": round(baud, 1),
        "method": method,
        "bit_count": 0,
        "note": f"{method} slicing error: {error}",
    }


def demodulate(
    corrected_iq: np.ndarray,
    modulation: str,
    sample_rate: float,
    noise_variance: Optional[float] = None,
    baud_rate_hint: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Top-level demodulator. Called from iq_analyzer.py after CFO correction.

    Args:
        corrected_iq:   CFO-corrected complex64 IQ samples.
        modulation:     HOC/ML modulation string e.g. BPSK, QPSK, FM.
        sample_rate:    Samples per second.
        noise_variance: From SNR metrics if available, else estimated internally.
        baud_rate_hint: Optional baud rate to narrow symbol timing search.

    Returns:
        dict with keys: hard_bits, soft_llrs, estimated_sps,
                        estimated_baud_hz, method, bit_count, note.
    NEVER crashes - always returns a valid dict.
    """
    mod_upper = modulation.upper().strip() if modulation else "UNKNOWN"

    # Analog carriers (APT video, AM/SSB voice, CW): there is no digital symbol
    # clock, so emitting a symbol-rate estimate would be fabricated evidence.
    if "ANALOG" in mod_upper:
        return {
            "hard_bits": None, "soft_llrs": None,
            "estimated_sps": None, "estimated_baud_hz": None,
            "method": "ANALOG", "bit_count": 0,
            "note": "Analog carrier - no digital symbol timing applies.",
        }

    # FM: demodulation = instantaneous frequency, already computed upstream
    if any(tag in mod_upper for tag in ("FM", "WBFM", "NBFM")):
        return {
            "hard_bits": None, "soft_llrs": None,
            "estimated_sps": None, "estimated_baud_hz": None,
            "method": "FM_AUDIO", "bit_count": 0,
            "note": "FM demodulation is instantaneous frequency - already in instantaneous.py.",
        }

    # AM/ASK: not yet implemented.
    # Matched on whole tokens rather than substrings: "AM" is a substring of
    # "16-QAM" and "64-QAM", so the original substring test swallowed every QAM
    # label and left the QAM branch below unreachable. It reported "AM/ASK
    # demodulator not yet implemented" for QAM signals and returned
    # estimated_baud_hz=None, which the forensic reporters then divided - an
    # HTTP 500 on any QAM capture.
    _tokens = set(mod_upper.replace("-", " ").replace("/", " ").replace("_", " ").split())
    if _tokens & {"AM", "DSB", "SSB", "ASK"}:
        return {
            "hard_bits": None, "soft_llrs": None,
            "estimated_sps": None, "estimated_baud_hz": None,
            "method": "UNSUPPORTED", "bit_count": 0,
            "note": "AM/ASK demodulator not yet implemented. Roadmap item.",
        }

    # Unidentified input (NOISE / UNKNOWN): no modulation was classified, so
    # there is no validated symbol clock. The timing estimator nonetheless runs
    # happily on the autocorrelation of noise and returns a plausible-looking
    # figure - a noise-only capture reported "Estimated Baud Rate: 285.71 kBd"
    # while the same record admitted "Demodulation Method: UNSUPPORTED" and
    # "Bits Sliced: 0". Publishing that is fabricated evidence, so report the
    # timing as unavailable instead.
    if _tokens & {"NOISE", "UNKNOWN", "NONE"}:
        return {
            "hard_bits": None, "soft_llrs": None,
            "estimated_sps": None, "estimated_baud_hz": None,
            "method": "UNSUPPORTED", "bit_count": 0,
            "note": f"{modulation}: no modulation identified - no symbol timing applies.",
        }

    # Estimate symbol timing for all digital modulations
    try:
        sps = estimate_samples_per_symbol(
            corrected_iq, sample_rate, baud_rate_hint=baud_rate_hint
        )
        estimated_baud = sample_rate / sps if sps > 0 else 0.0
    except Exception as e:
        return {
            "hard_bits": None, "soft_llrs": None,
            "estimated_sps": None, "estimated_baud_hz": None,
            "method": "UNSUPPORTED", "bit_count": 0,
            "note": f"Symbol timing estimation failed: {e}",
        }

    if noise_variance is None or noise_variance <= 0:
        noise_variance = _estimate_noise_variance(corrected_iq)

    # BPSK
    if "BPSK" in mod_upper:
        try:
            hard_bits, soft_llrs = _slice_bpsk(corrected_iq, sps, noise_variance)
            return {
                "hard_bits": hard_bits, "soft_llrs": soft_llrs,
                "estimated_sps": round(sps, 2),
                "estimated_baud_hz": round(estimated_baud, 1),
                "method": "BPSK",
                "bit_count": len(hard_bits),
                "note": f"BPSK: {len(hard_bits)} bits at ~{estimated_baud:.0f} baud.",
            }
        except Exception as e:
            return _error_fallback("BPSK", sps, estimated_baud, str(e))

    # QPSK / PSK family
    if any(tag in mod_upper for tag in ("QPSK", "PSK")):
        try:
            hard_bits, soft_llrs = _slice_qpsk(corrected_iq, sps, noise_variance)
            return {
                "hard_bits": hard_bits, "soft_llrs": soft_llrs,
                "estimated_sps": round(sps, 2),
                "estimated_baud_hz": round(estimated_baud, 1),
                "method": "QPSK",
                "bit_count": len(hard_bits),
                "note": f"QPSK: {len(hard_bits)} bits ({len(hard_bits)//2} symbols) at ~{estimated_baud:.0f} baud.",
            }
        except Exception as e:
            return _error_fallback("QPSK", sps, estimated_baud, str(e))

    # Higher-order QAM: symbol timing available, constellation slicer is roadmap
    if any(tag in mod_upper for tag in ("QAM", "PAM")):
        return {
            "hard_bits": None, "soft_llrs": None,
            "estimated_sps": round(sps, 2),
            "estimated_baud_hz": round(estimated_baud, 1),
            "method": "UNSUPPORTED", "bit_count": 0,
            "note": f"{modulation} requires ML-assisted equalization - roadmap item.",
        }

    # Catch-all
    return {
        "hard_bits": None, "soft_llrs": None,
        "estimated_sps": round(sps, 2),
        "estimated_baud_hz": round(estimated_baud, 1),
        "method": "UNSUPPORTED", "bit_count": 0,
        "note": f"Modulation {modulation!r} not supported.",
    }
