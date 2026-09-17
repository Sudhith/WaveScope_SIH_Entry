"""
WaveScope Master WAV Signal Analyzer
Executes comprehensive forensic audio and RF-demodulated signal parameter extraction.
Auto-detects whether stereo WAV is audio or SDR I/Q transmission.
"""

import numpy as np
from typing import Dict, Any, Optional

from ..parsers.wav_parser import WAVParser
from .spectral import compute_power_metrics, compute_welch_psd, compute_spectrogram
from .bandwidth import calculate_occupied_bandwidth, calculate_ndb_bandwidth
from .instantaneous import extract_instantaneous_parameters
from .noise import estimate_noise_floor_min_stats, calculate_snr
from .dtmf import detect_dtmf_sequence
from .ctcss import detect_ctcss_tone
from .iq_analyzer import analyze_iq_signal


def analyze_wav_signal(
    file_path: str,
    max_duration_s: Optional[float] = 30.0,
    fft_size: int = 1024,
    center_freq_hz: Optional[float] = 0.0,
) -> Dict[str, Any]:
    """
    Master analyzer for .wav audio files.
    If stereo audio is detected as an SDR I/Q capture (Left=I, Right=Q),
    it automatically routes it through the complete RF IQ analysis pipeline!
    """
    # 1. Read WAV file and inspect header
    data, sample_rate, meta = WAVParser.read_audio(file_path, max_duration_s=max_duration_s)

    # 2. Check for SDR I/Q Stereo Capture
    if meta.get("is_sdr_iq", False):
        iq_samples = WAVParser.extract_iq_from_stereo(data)
        iq_result = analyze_iq_signal(
            iq_samples=iq_samples,
            sample_rate=float(sample_rate),
            center_freq_hz=float(center_freq_hz or 0.0),
            fft_size=fft_size,
            # Frames == IQ samples for a stereo I/Q capture, so coverage is
            # reported against the whole recording, not just what was read.
            total_captured_samples=meta.get("total_frames"),
        )
        iq_result["source_type"] = "SDR_IQ_STEREO_WAV"
        iq_result["wav_metadata"] = meta
        return iq_result

    # 3. Regular Audio Processing (Voice, Tones, Radio Demodulation)
    # If stereo natural audio, average to mono for spectral analysis
    if data.ndim == 2:
        mono_data = np.mean(data, axis=1)
    else:
        mono_data = data

    n_samples = len(mono_data)
    duration_s = n_samples / sample_rate

    # Power metrics
    power = compute_power_metrics(mono_data)

    # Welch PSD
    freqs, psd_db, spec_metrics = compute_welch_psd(
        mono_data, float(sample_rate), nperseg=min(fft_size, n_samples)
    )
    psd_linear = 10.0 ** (psd_db / 10.0)

    # Bandwidth calculations
    obw = calculate_occupied_bandwidth(freqs, psd_linear, power_fraction=0.99)
    bw_3db = calculate_ndb_bandwidth(freqs, psd_db, drop_db=3.0)

    # Instantaneous envelope & pitch/frequency tracking via Hilbert transform
    inst_params = extract_instantaneous_parameters(mono_data, float(sample_rate))

    # DTMF sequence detection (Touch-tone dialing)
    dtmf_sequence = detect_dtmf_sequence(mono_data, float(sample_rate))
    dtmf_digits_str = "".join(d["digit"] for d in dtmf_sequence)

    # CTCSS subaudible squelch tone detection (<300 Hz)
    ctcss = detect_ctcss_tone(mono_data, float(sample_rate))

    # Noise Floor & SNR estimation from audio PSD
    noise_floor_db = estimate_noise_floor_min_stats(psd_db)
    snr_metrics = calculate_snr(psd_linear, freqs, noise_floor_db)

    # Zero Crossing Rate (Voice Activity Indicator)
    zero_crossings = np.sum(np.diff(np.sign(mono_data) != 0))
    zcr = float(zero_crossings / (n_samples + 1e-12))

    # Real STFT Spectrogram for audio
    spectrogram_data = compute_spectrogram(
        mono_data, float(sample_rate),
        nperseg=min(512, n_samples),
        max_time_slices=100,
    )

    # Constellation: for audio show amplitude envelope in I/Q plane
    step = max(1, n_samples // 2000)
    constellation_i = mono_data[::step].tolist()
    constellation_q = (np.zeros(len(mono_data[::step]))).tolist()

    # Time-Domain Audio Waveform Analysis (first 400 samples)
    n_time_pts = min(400, n_samples)
    t_ms = (np.arange(n_time_pts) / float(sample_rate) * 1e3).tolist()
    time_domain = {
        "time_ms": [round(t, 2) for t in t_ms],
        "amplitude": mono_data[:n_time_pts].tolist(),
    }

    # Message identification for audio files
    if dtmf_digits_str:
        audio_msg = f"Dialed DTMF Digits: {dtmf_digits_str}"
    elif ctcss.get("detected"):
        audio_msg = f"CTCSS Radio Squelch Tone: {ctcss['tone_hz']} Hz"
    else:
        audio_msg = f"Audio/Voice transmission (Peak: {spec_metrics['peak_freq_hz']} Hz, ZCR: {round(zcr, 3)})"

    return {
        "source_type": "AUDIO_WAV",
        "wav_metadata": meta,
        "summary": {
            "duration_s": round(duration_s, 3),
            # `total_samples` mirrors the I/Q result schema (samples actually
            # analyzed) so every downstream reporter can read one field name.
            "total_samples": int(n_samples),
            # Honest coverage: a truncated audio capture must never claim 100%.
            "analyzed_samples": int(n_samples),
            "total_captured_samples": int(meta.get("total_frames") or n_samples),
            "analysis_coverage_pct": round(
                100.0 * n_samples / float(meta.get("total_frames") or n_samples), 2
            ),
            "captured_duration_s": round(
                float(meta.get("total_frames") or n_samples) / float(sample_rate), 3
            ),
            "sample_rate_hz": sample_rate,
            "channels": meta["num_channels"],
            "bits_per_sample": meta["bits_per_sample"],
            "peak_freq_hz": spec_metrics["peak_freq_hz"],
            "occupied_bandwidth_hz": obw["obw_hz"],
            "modulation_candidate": "AUDIO/VOICE",
            "confidence": 1.0,
            "estimated_snr_db": snr_metrics["snr_db"],
            "snr_measurable": snr_metrics.get("snr_measurable", True),
            "noise_floor_dbm_hz": snr_metrics["noise_floor_dbm_hz"],
            "cfo_hz": 0.0,
            "detected_dtmf": dtmf_digits_str if dtmf_digits_str else "None",
            "detected_ctcss_tone": f"{ctcss['tone_hz']} Hz" if ctcss.get("detected") else "None",
            "detected_message": audio_msg,
            "payload_assessment": "ANALOG_AUDIO",
            "zero_crossing_rate": round(zcr, 4),
        },
        "power": power,
        "bandwidth": {
            "obw_99_hz": obw["obw_hz"],
            "bw_3db_hz": bw_3db.get("bw_3db_hz", 0.0),
            "f_low_hz": obw["f_low_hz"],
            "f_high_hz": obw["f_high_hz"],
        },
        "instantaneous": inst_params,
        "dtmf": {
            "digits": dtmf_digits_str,
            "events": dtmf_sequence,
        },
        "ctcss": ctcss,
        "spectrum": {
            "frequencies_hz": freqs.tolist(),
            "psd_db": psd_db.tolist(),
            "peak_power_db": spec_metrics["peak_power_db"],
        },
        "spectrogram": spectrogram_data,
        "time_domain": time_domain,
        "constellation": {
            "i": constellation_i,
            "q": constellation_q,
            "sample_count": len(constellation_i),
        },
        "evm": {
            "evm_pct": None,
            "evm_db": None,
            "method": "not_applicable_audio",
        },
    }
