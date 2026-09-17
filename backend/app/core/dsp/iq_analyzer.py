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
from .payload_analyzer import analyze_payload
from .interleaver_detector import detect_interleaving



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

    # ADC Saturation & Front-End Overdrive Detection (PySDR recommendation)
    # Detects if receiver ADC saturated/clipped, causing false spectral sidelobes.
    # Applies to fixed-point scaled ADCs where full scale is normalized to [-1.0, 1.0].
    max_amp = float(np.max(np.abs(iq_samples)))
    if max_amp <= 1.05:
        clip_thresh = 0.985
        clipped_count = int(np.sum((np.abs(np.real(iq_samples)) >= clip_thresh) | 
                                   (np.abs(np.imag(iq_samples)) >= clip_thresh)))
        saturation_pct = round(float(clipped_count / n_samples * 100.0), 2)
    else:
        saturation_pct = 0.0
    is_saturated = saturation_pct >= 0.5

    # 5. Instantaneous Parameters & CFO
    inst_params = extract_instantaneous_parameters(iq_samples, sample_rate)
    cfo = inst_params.get("cfo_hz", 0.0)

    # De-rotate the IQ stream by removing CFO before statistical AMC
    # This prevents carrier rotation from artificially zeroing out C20 (circularity)
    corrected_iq = correct_carrier_offset(iq_samples, cfo, sample_rate)

    # 6. Higher-Order Cumulants & Deterministic AMC (on de-rotated signal)
    cums = compute_higher_order_cumulants(corrected_iq)
    pred_mod_hoc, hoc_conf = classify_by_cumulants(cums, snr_db=snr_metrics.get("snr_db"))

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

    # Serialize summary with sample of hard bits for UI display
    sample_bits = []
    if demod_result.get("hard_bits") is not None and len(demod_result["hard_bits"]) > 0:
        sample_bits = [int(b) for b in demod_result["hard_bits"][:256]]

    demod_summary = {
        "method": demod_result["method"],
        "bit_count": demod_result["bit_count"],
        "estimated_sps": demod_result["estimated_sps"],
        "estimated_baud_hz": demod_result["estimated_baud_hz"],
        "note": demod_result["note"],
        "bits_sample": sample_bits,
    }

    # 6c. Blind FEC & Channel Code Identification (NASA K=7, GSM K=5, or Blind GF(2) Rank)
    fec_result = identify_channel_code(demod_result.get("hard_bits"), demod_result.get("soft_llrs"))

    # 6d. Blind Payload & Message Extraction (ASCII strings, sync markers, Shannon entropy)
    payload_result = analyze_payload(demod_result.get("hard_bits"))

    # 6e. Blind Interleaving Detection & Deinterleaving (Hemanth XPLORE Phase 3D.6)
    interleaver_result = detect_interleaving(
        demod_result.get("hard_bits"),
        shannon_entropy=payload_result.get("shannon_entropy", 0.0),
    )

    # 6f. Time-Domain Waveform Analysis (first 400 samples)
    n_time_pts = min(400, n_samples)
    t_us = (np.arange(n_time_pts) / sample_rate * 1e6).tolist()
    time_domain = {
        "time_us": [round(t, 2) for t in t_us],
        "i": np.real(iq_samples[:n_time_pts]).tolist(),
        "q": np.imag(iq_samples[:n_time_pts]).tolist(),
        "magnitude": np.abs(iq_samples[:n_time_pts]).tolist(),
    }

    # 7. Burst Detection (Schmitt Trigger with Hysteresis)
    bursts = detect_bursts_hysteresis(iq_samples, sample_rate)

    # 8. De-rotated Constellation Points (Decimated for fast visualization)
    step = max(1, len(corrected_iq) // max_constellation_points)
    sampled_constellation = corrected_iq[::step]

    # 9. Real STFT Spectrogram (time-frequency waterfall)
    # Limit to 200 time slices for fast JSON serialization
    spectrogram_data = compute_spectrogram(
        iq_samples, sample_rate,
        nperseg=min(256, n_samples),
        max_time_slices=100,
    )

    # 10. Actual EVM Measurement (Error Vector Magnitude)
    # EVM% = RMS(error vector) / RMS(ideal symbol) * 100
    evm_pct = None
    evm_db = None
    try:
        hard_bits = demod_result.get("hard_bits")
        sps = demod_result.get("estimated_sps") or 1
        sps_int = max(1, int(round(sps)))
        offset = sps_int // 2
        indices = offset + np.arange(len(corrected_iq) // sps_int) * sps_int
        valid_idx = indices[indices < len(corrected_iq)]
        sampled_syms = corrected_iq[valid_idx]
        avg_pwr = float(np.mean(np.abs(sampled_syms) ** 2)) + 1e-12
        sampled_norm = sampled_syms / np.sqrt(avg_pwr)

        if "BPSK" in pred_mod_hoc.upper() and hard_bits is not None and len(hard_bits) > 0:
            # BPSK ideal: ±1 on real axis
            n_sym = min(len(hard_bits), len(sampled_norm))
            ideal = (2.0 * hard_bits[:n_sym].astype(np.float32) - 1.0) + 0j
            err = sampled_norm[:n_sym] - ideal
            evm_pct = float(np.sqrt(np.mean(np.abs(err)**2)) / np.sqrt(np.mean(np.abs(ideal)**2)) * 100.0)
            evm_db = float(20.0 * np.log10(evm_pct / 100.0 + 1e-12))

        elif "QPSK" in pred_mod_hoc.upper() and hard_bits is not None and len(hard_bits) >= 2:
            # QPSK ideal: (±1±1j)/√2
            n_sym = min(len(hard_bits) // 2, len(sampled_norm))
            i_ideal = (2.0 * hard_bits[:n_sym*2:2].astype(np.float32) - 1.0) / np.sqrt(2)
            q_ideal = (2.0 * hard_bits[1:n_sym*2:2].astype(np.float32) - 1.0) / np.sqrt(2)
            ideal = (i_ideal + 1j * q_ideal)
            err = sampled_norm[:n_sym] - ideal
            evm_pct = float(np.sqrt(np.mean(np.abs(err)**2)) / np.sqrt(np.mean(np.abs(ideal)**2)) * 100.0)
            evm_db = float(20.0 * np.log10(evm_pct / 100.0 + 1e-12))
    except Exception:
        pass  # EVM is best-effort; never crash pipeline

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
            "interleaving_status": interleaver_result["status"],
            "interleaving_family": interleaver_result["family"],
            "detected_message": payload_result["detected_message"],
            "payload_assessment": payload_result["entropy_assessment"],
            "shannon_entropy": payload_result["shannon_entropy"],
            "adc_saturation_detected": is_saturated,
            "saturation_percentage": saturation_pct,
            "evm_pct": round(evm_pct, 2) if evm_pct is not None else None,
            "evm_db": round(evm_db, 2) if evm_db is not None else None,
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
        "interleaving": interleaver_result,
        "payload": payload_result,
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
        "spectrogram": spectrogram_data,
        "time_domain": time_domain,
        "evm": {
            "evm_pct": round(evm_pct, 2) if evm_pct is not None else None,
            "evm_db": round(evm_db, 2) if evm_db is not None else None,
            "method": "BPSK/QPSK ideal constellation distance" if evm_pct is not None else "not_computed",
        },
    }
