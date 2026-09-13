"""
WaveScope Master IQ Signal Analyzer
Coordinates multi-stage DSP pipeline for raw complex baseband files.
"""

import numpy as np
from typing import Dict, Any, Optional

from .spectral import compute_power_metrics, compute_welch_psd, compute_spectrogram
from .bandwidth import calculate_occupied_bandwidth, calculate_ndb_bandwidth
from .instantaneous import extract_instantaneous_parameters, correct_carrier_offset
from .cumulants import compute_higher_order_cumulants, classify_by_cumulants
from .burst_detector import detect_bursts_hysteresis
from .noise import estimate_noise_floor_min_stats, calculate_snr
from .demodulator import demodulate
from .fec_identifier import identify_channel_code



def analyze_iq_signal(
    iq_samples: np.ndarray,
    sample_rate: float,
    center_freq_hz: float = 0.0,
    fft_size: int = 1024,
    max_constellation_points: int = 2000,
) -> Dict[str, Any]:
    """
    Executes end-to-end automated parameter extraction on complex IQ signal.
    """
    n_samples = len(iq_samples)
    duration_s = n_samples / sample_rate

    # 1. Power Metrics
    power_metrics = compute_power_metrics(iq_samples)

    # 2. Welch PSD
    freqs_shifted, psd_db, spectral_metrics = compute_welch_psd(
        iq_samples, sample_rate, nperseg=min(fft_size, n_samples)
    )
    psd_linear = 10.0 ** (psd_db / 10.0)

    # 3. Noise Floor & SNR
    noise_floor_db = estimate_noise_floor_min_stats(psd_db)
    snr_metrics = calculate_snr(psd_linear, freqs_shifted, noise_floor_db)

    # 4. Bandwidth
    obw = calculate_occupied_bandwidth(freqs_shifted, psd_linear, power_fraction=0.99)
    bw_3db = calculate_ndb_bandwidth(freqs_shifted, psd_db, drop_db=3.0)

    # 5. Instantaneous Parameters & CFO
    inst_params = extract_instantaneous_parameters(iq_samples, sample_rate)
    cfo = inst_params.get("cfo_hz", 0.0)

    # De-rotate the IQ stream by removing CFO before statistical AMC
    # This prevents carrier rotation from artificially zeroing out C20 (circularity)
    corrected_iq = correct_carrier_offset(iq_samples, cfo, sample_rate)

    # 6. Higher-Order Cumulants & Deterministic AMC (on de-rotated signal)
    cums = compute_higher_order_cumulants(corrected_iq)
    pred_mod_hoc, hoc_conf = classify_by_cumulants(cums)

    # 6b. Real Demodulation -> hard bits + soft LLRs for downstream FEC
    # Noise variance from SNR metrics for accurate LLR scaling.
    noise_var = snr_metrics.get("noise_variance", None)
    demod_result = demodulate(
        corrected_iq=corrected_iq,
        modulation=pred_mod_hoc,
        sample_rate=sample_rate,
        noise_variance=noise_var,
        baud_rate_hint=None,
    )

    # Serialize summary (numpy arrays stay in demod_result for FEC use, not in JSON)
    demod_summary = {
        "method": demod_result["method"],
        "bit_count": demod_result["bit_count"],
        "estimated_sps": demod_result["estimated_sps"],
        "estimated_baud_hz": demod_result["estimated_baud_hz"],
        "note": demod_result["note"],
    }

    # 6c. Blind FEC & Channel Code Identification (NASA K=7, GSM K=5, or Blind GF(2) Rank)
    fec_result = identify_channel_code(demod_result.get("hard_bits"), demod_result.get("soft_llrs"))

    # 7. Burst Detection (Schmitt Trigger with Hysteresis)
    bursts = detect_bursts_hysteresis(iq_samples, sample_rate)

    # 8. De-rotated Constellation Points (Decimated for fast visualization)
    step = max(1, len(corrected_iq) // max_constellation_points)
    sampled_constellation = corrected_iq[::step]

    # Calculate EVM proxy
    papr = cums.get("papr_linear", 1.0)

    return {
        "summary": {
            "total_samples": n_samples,
            "sample_rate_hz": sample_rate,
            "center_freq_hz": center_freq_hz,
            "duration_s": round(duration_s, 4),
            "estimated_snr_db": snr_metrics["snr_db"],
            "noise_floor_dbm_hz": snr_metrics["noise_floor_dbm_hz"],
            "occupied_bandwidth_hz": obw["obw_hz"],
            "peak_frequency_hz": round(center_freq_hz + spectral_metrics["peak_freq_hz"], 2),
            "cfo_hz": inst_params["cfo_hz"],
            "modulation_candidate": pred_mod_hoc,
            "confidence": hoc_conf,
            "channel_coding": fec_result["identified_fec"],
            "coding_standard": fec_result["standard_name"],
            "coding_confidence": fec_result["confidence"],
        },
        "power": power_metrics,
        "bandwidth": {
            "obw_99_hz": obw["obw_hz"],
            "bw_3db_hz": bw_3db.get("bw_3db_hz", 0.0),
            "f_low_hz": obw["f_low_hz"],
            "f_high_hz": obw["f_high_hz"],
        },
        "cumulants": cums,
        "instantaneous": inst_params,
        "demodulation": demod_summary,
        "fec_identification": fec_result,
        "bursts": bursts,

        "constellation": {
            "i": np.real(sampled_constellation).tolist(),
            "q": np.imag(sampled_constellation).tolist(),
            "sample_count": len(sampled_constellation),
        },
        "spectrum": {
            "frequencies_hz": freqs_shifted.tolist(),
            "psd_db": psd_db.tolist(),
            "peak_power_db": spectral_metrics["peak_power_db"],
        },
    }
