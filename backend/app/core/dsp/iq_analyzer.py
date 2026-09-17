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
from .evm import measure_evm
from .burst_detector import detect_bursts_hysteresis
from .noise import estimate_noise_floor_min_stats, calculate_snr
from .demodulator import demodulate
from .fec_identifier import identify_channel_code
from .payload_analyzer import analyze_payload
from .interleaver_detector import detect_interleaving
from .apt import detect_analog_signature



def analyze_iq_signal(
    iq_samples: np.ndarray,
    sample_rate: float,
    center_freq_hz: float = 0.0,
    fft_size: int = 1024,
    max_constellation_points: int = 2000,
    total_captured_samples: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Executes end-to-end automated parameter extraction on complex IQ signal.

    Args:
        total_captured_samples: original capture length when only a prefix was
            loaded (streaming ingest cap). Enables honest coverage reporting:
            summary.analyzed_samples / total_captured_samples /
            analysis_coverage_pct. A forensic tool must never present a
            partial analysis as if it covered the whole file.
    """
    n_samples = len(iq_samples)
    duration_s = n_samples / sample_rate
    total_captured = int(total_captured_samples) if total_captured_samples else n_samples
    coverage_pct = round(100.0 * n_samples / total_captured, 2) if total_captured else 100.0

    # 1. Power Metrics
    power_metrics = compute_power_metrics(iq_samples)

    # 2. Welch PSD
    freqs_shifted, psd_db, spectral_metrics = compute_welch_psd(
        iq_samples, sample_rate, nperseg=min(fft_size, n_samples)
    )
    psd_linear = 10.0 ** (psd_db / 10.0)

    # 3. Noise Floor & SNR  (exact total-power decomposition, see noise.py)
    noise_floor_db = estimate_noise_floor_min_stats(psd_db)
    snr_metrics = calculate_snr(
        psd_linear,
        freqs_shifted,
        noise_floor_db,
        total_power_linear=power_metrics["p_mean_linear"],
    )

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
    pred_mod_hoc, hoc_conf = classify_by_cumulants(
        cums,
        snr_db=snr_metrics.get("snr_db"),
    )

    # 6a. Degenerate-input guard: a capture carrying no energy at all (an
    # all-zero file, or a constant stream) has no signal to classify. Its
    # cumulants are identically zero and the classifier still produced a
    # confident verdict - a real 4 KB all-zero .iq file was reported as
    # "FM, confidence 0.88". Zero energy is the one case where the answer is
    # certain, so state it instead of guessing from zeros.
    if float(power_metrics["p_mean_linear"]) <= 0.0:
        pred_mod_hoc = "NOISE"
        hoc_conf = 1.0

    # 6b. Analog-carrier identification (see apt.py).
    # An analog downlink's kappa42 can land inside the 16-QAM window: this build
    # reported "16-QAM, confidence 0.91" for a real NOAA APT capture while its
    # own payload stage simultaneously reported no digital bits at all. The APT
    # video line rate is EXACTLY 2.000 Hz, which random-data digital modulation
    # cannot synthesize (measured separation: +47.5 dB on real APT versus
    # <= +6.6 dB for every BPSK/QPSK/16-QAM and FM control), so it identifies
    # the analog class instead of force-fitting a constellation.
    analog_sig = detect_analog_signature(
        corrected_iq,
        sample_rate,
        three_db_bw_hz=bw_3db.get("bw_3db_hz"),
    )
    if analog_sig.get("detected"):
        pred_mod_hoc = "ANALOG-APT"
        hoc_conf = float(analog_sig.get("confidence", 0.9))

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

    # 10. Actual EVM Measurement (Error Vector Magnitude) — see evm.py
    evm_result = measure_evm(
        corrected_iq=corrected_iq,
        pred_mod=pred_mod_hoc,
        hard_bits=demod_result.get("hard_bits"),
        estimated_sps=demod_result.get("estimated_sps"),
    )

    return {
        "summary": {
            "total_samples": n_samples,
            "analyzed_samples": n_samples,
            "total_captured_samples": total_captured,
            "analysis_coverage_pct": coverage_pct,
            "sample_rate_hz": sample_rate,
            "center_freq_hz": center_freq_hz,
            "duration_s": round(duration_s, 4),
            "captured_duration_s": round(total_captured / sample_rate, 4) if sample_rate else 0.0,
            "estimated_snr_db": snr_metrics["snr_db"],
            "snr_measurable": snr_metrics.get("snr_measurable", True),
            "noise_floor_dbm_hz": snr_metrics["noise_floor_dbm_hz"],
            "occupied_bandwidth_hz": obw["obw_hz"],
            "peak_frequency_hz": round(center_freq_hz + spectral_metrics["peak_freq_hz"], 2),
            "cfo_hz": inst_params["cfo_hz"],
            "modulation_candidate": pred_mod_hoc,
            "confidence": hoc_conf,
            "analog_standard": analog_sig.get("standard") if analog_sig.get("detected") else None,
            "analog_line_strength_db": analog_sig.get("line_strength_db") if analog_sig.get("detected") else None,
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
            "evm_pct": evm_result["evm_pct"],
            "evm_db": evm_result["evm_db"],
        },
        "power": power_metrics,
        "bandwidth": {
            "obw_99_hz": obw["obw_hz"],
            "bw_3db_hz": bw_3db.get("bw_3db_hz", 0.0),
            "f_low_hz": obw["f_low_hz"],
            "f_high_hz": obw["f_high_hz"],
        },
        "cumulants": cums,
        "analog_identification": analog_sig,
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
        "evm": evm_result,
    }
