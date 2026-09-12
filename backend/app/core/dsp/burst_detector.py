"""
WaveScope Burst Detection Engine
Implements Schmitt Trigger with hysteresis gap to segment transmissions cleanly.
"""

import numpy as np
from typing import List, Dict, Any


def detect_bursts_hysteresis(
    iq_samples: np.ndarray,
    sample_rate: float,
    frame_samples: int = 512,
    hysteresis_db: float = 6.0,
    snr_margin_db: float = 6.0,
    min_duration_s: float = 0.005,
) -> Dict[str, Any]:
    """
    Detects signal bursts using a dual-threshold Schmitt trigger.
    State changes to ON when power > High Threshold;
    State changes to OFF when power < Low Threshold.
    """
    total_samples = len(iq_samples)
    n_frames = total_samples // frame_samples
    if n_frames < 2:
        return {"burst_count": 0, "bursts": [], "duty_cycle_pct": 0.0}

    # Reshape and compute short-time frame power
    trimmed = iq_samples[: n_frames * frame_samples]
    frames = trimmed.reshape(n_frames, frame_samples)
    frame_pwr = np.mean(np.abs(frames) ** 2, axis=1)
    frame_db = 10.0 * np.log10(frame_pwr + 1e-15)

    # Estimate noise floor using bottom 20th percentile
    noise_floor_db = float(np.percentile(frame_db, 20))

    threshold_high = noise_floor_db + snr_margin_db + (hysteresis_db / 2.0)
    threshold_low = noise_floor_db + snr_margin_db - (hysteresis_db / 2.0)

    bursts = []
    state = "OFF"
    start_frame = 0

    for i, pwr in enumerate(frame_db):
        if state == "OFF":
            if pwr >= threshold_high:
                state = "ON"
                start_frame = i
        elif state == "ON":
            if pwr < threshold_low:
                state = "OFF"
                dur_s = (i - start_frame) * (frame_samples / sample_rate)
                if dur_s >= min_duration_s:
                    bursts.append({
                        "start_sample": start_frame * frame_samples,
                        "end_sample": i * frame_samples,
                        "start_time_s": round(start_frame * (frame_samples / sample_rate), 4),
                        "end_time_s": round(i * (frame_samples / sample_rate), 4),
                        "duration_s": round(dur_s, 4),
                        "peak_power_db": round(float(np.max(frame_db[start_frame:i])), 2),
                    })

    # Close trailing burst if signal ended while ON
    if state == "ON":
        dur_s = (n_frames - start_frame) * (frame_samples / sample_rate)
        if dur_s >= min_duration_s:
            bursts.append({
                "start_sample": start_frame * frame_samples,
                "end_sample": total_samples,
                "start_time_s": round(start_frame * (frame_samples / sample_rate), 4),
                "end_time_s": round(total_samples / sample_rate, 4),
                "duration_s": round(dur_s, 4),
                "peak_power_db": round(float(np.max(frame_db[start_frame:])), 2),
            })

    total_burst_time_s = sum(b["duration_s"] for b in bursts)
    total_time_s = total_samples / sample_rate
    duty_cycle = (total_burst_time_s / total_time_s * 100.0) if total_time_s > 0 else 0.0

    return {
        "burst_count": len(bursts),
        "total_burst_time_s": round(total_burst_time_s, 4),
        "duty_cycle_pct": round(duty_cycle, 2),
        "noise_floor_db": round(noise_floor_db, 2),
        "threshold_high_db": round(threshold_high, 2),
        "threshold_low_db": round(threshold_low, 2),
        "bursts": bursts,
    }
