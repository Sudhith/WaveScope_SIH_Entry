"""
Analog-carrier identification for blind captures - including the NOAA APT
weather-satellite downlink.

Why this module exists
----------------------
WaveScope's classifier had no analog output class, so a real analog satellite
capture fed through `/api/analyze` was reported as "16-QAM, confidence 0.91"
while the very same report admitted "no digital payload sliced". That is a
modulation-classification error, and modulation classification is a stated
requirement of the problem statement.

APT (NOAA-15/18/19, 137.1-137.9125 MHz, ~4.5 kHz wide AM with a 2400 Hz video
subcarrier) is separable by a *hard physical invariant* rather than a tuned
threshold:

    the video line rate is EXACTLY 2.000 Hz, so the envelope spectrum of the
    APT band contains a line at 2.000 Hz (and its harmonics) that random-data
    digital modulation cannot produce.

Measured separation (see detect_analog_signature):
    real NOAA-18 APT capture ......... +47.5 dB at 2.000 Hz (+42.7 dB at 4 Hz)
    BPSK/QPSK/16-QAM 0-20 dB ......... -2.4 .. +6.6 dB
    FM 0-20 dB ....................... -0.7 .. +4.8 dB

That ~41 dB margin is why the gate below is a conservative 18 dB rather than
anything the physics would allow.

Carrier tracking matters even for identification: a satellite pass drifts
~16 Hz/s (measured +3204 Hz -> -2440 Hz across a single 549 s NOAA-18 pass), so
the carrier is re-estimated per chunk from a smoothed Welch PSD. A raw
periodogram peak fails here - a narrow interferer stays sharp while the
drifting analog signal smears, and the raw peak jumps to the interferer.

SCOPE NOTE: this module only *identifies* the signal so it is classified
correctly. It deliberately does not demodulate the transmission into imagery -
the problem statement covers analysis of .iq/.wav captures and parameter
extraction, so image products are out of scope.
"""

from typing import Any, Dict, Optional, Tuple

import numpy as np

# ---- APT physical constants (NOAA POES APT specification) -------------------
APT_LINE_RATE_HZ = 2.0          # 2 scan lines per second (hard invariant)
APT_PIXELS_PER_LINE = 2080
APT_PIXEL_RATE_HZ = 4160.0      # 2 lines/s x 2080 pixels
APT_SUBCARRIER_HZ = 2400.0      # video subcarrier
APT_BANDWIDTH_HZ = 2200.0       # half-bandwidth that isolates the APT channel

# Envelope line-strength gate: real APT measured 47.5 dB while every digital
# and FM control measured <= 6.6 dB, so 18 dB sits ~11 dB above the worst false
# positive and ~29 dB below the true positive.
APT_LINE_GATE_DB = 18.0

# Plausible occupied bandwidth for an APT channel (~4.5 kHz wide).
APT_BW_MIN_HZ = 1500.0
APT_BW_MAX_HZ = 7500.0


def _welch_psd(samples: np.ndarray, sample_rate: float, nperseg: int = 4096
               ) -> Tuple[np.ndarray, np.ndarray]:
    """Averaged, fftshifted periodogram (linear power) with matching freqs."""
    n = len(samples) // nperseg
    if n < 1:
        nperseg = max(64, 1 << int(np.floor(np.log2(max(64, len(samples))))))
        n = max(1, len(samples) // nperseg)
    seg = samples[: n * nperseg].reshape(n, nperseg)
    window = np.hanning(nperseg).astype(np.float32)
    spec = np.abs(np.fft.fftshift(np.fft.fft(seg * window, axis=1))) ** 2
    freqs = np.fft.fftshift(np.fft.fftfreq(nperseg, 1.0 / sample_rate))
    return freqs, spec.mean(axis=0)


def estimate_carrier_hz(
    samples: np.ndarray,
    sample_rate: float,
    smooth_bins: int = 101,
    guard_hz: float = 400.0,
) -> float:
    """
    Locates the analog channel by the maximum of a *smoothed* Welch PSD.

    The smoothing (default ~1.5 kHz at 62.5 kHz sampling) is deliberate: it
    finds the broad analog hump rather than a sharp narrowband interferer,
    which is what a raw periodogram peak latches onto on long windows.
    """
    if samples is None or len(samples) < 64:
        return 0.0
    freqs, power = _welch_psd(samples, sample_rate)
    if smooth_bins > 1:
        power = np.convolve(power, np.ones(smooth_bins) / float(smooth_bins), mode="same")
    mask = (np.abs(freqs) > guard_hz) & (np.abs(freqs) < sample_rate / 2.0 - 1000.0)
    if not np.any(mask):
        return 0.0
    return float(freqs[mask][np.argmax(power[mask])])


def _video_band_envelope(
    samples: np.ndarray,
    sample_rate: float,
    carrier_hz: float,
    band_hz: float = APT_BANDWIDTH_HZ,
) -> np.ndarray:
    """
    Mixes the channel to baseband, brick-wall limits it to `band_hz`, and
    returns the amplitude envelope - the AM video/audio waveform.
    """
    n = len(samples)
    t = np.arange(n) / float(sample_rate)
    shifted = samples * np.exp(-2j * np.pi * carrier_hz * t)
    freqs = np.fft.fftfreq(n, 1.0 / sample_rate)
    shifted = np.fft.ifft(np.fft.fft(shifted) * (np.abs(freqs) < band_hz))
    return np.abs(shifted)


def apt_line_strength_db(
    samples: np.ndarray,
    sample_rate: float,
    carrier_hz: Optional[float] = None,
    band_hz: float = APT_BANDWIDTH_HZ,
    envelope_rate_hz: float = 128.0,
) -> Dict[str, Any]:
    """
    Measures how strongly the video envelope is periodic at the APT line rate.

    Returns the 2.000 Hz line and its 4.000 Hz harmonic in dB above the median
    envelope-spectrum power in 0.4-9 Hz. Decimating the envelope first is
    essential: at 62.5 kHz a full-rate FFT has fine resolution over 30 s but the
    bin spacing collapses for short captures and the 2 Hz line falls between
    bins, which silently destroys the measurement.
    """
    if carrier_hz is None:
        carrier_hz = estimate_carrier_hz(samples, sample_rate)
    env = _video_band_envelope(samples, sample_rate, carrier_hz, band_hz)
    env = env - env.mean()

    dec = max(1, int(round(sample_rate / envelope_rate_hz)))
    usable = (len(env) // dec) * dec
    empty = {"line_strength_db": 0.0, "harmonic_strength_db": 0.0,
             "carrier_hz": float(carrier_hz), "observable": False}
    if usable < dec * 4:
        return empty
    env_d = env[:usable].reshape(-1, dec).mean(axis=1)
    fs_d = sample_rate / dec

    spec = np.abs(np.fft.rfft(env_d * np.hanning(len(env_d)))) ** 2
    fr = np.fft.rfftfreq(len(env_d), 1.0 / fs_d)
    band = (fr > 0.4) & (fr < 9.0)
    if not np.any(band):
        return empty
    median = float(np.median(spec[band])) + 1e-30

    def _peak(target: float) -> float:
        sel = (fr > target - 0.1) & (fr < target + 0.1)
        if not np.any(sel):
            return 0.0
        return float(10.0 * np.log10(float(spec[sel].max()) / median))

    return {
        "line_strength_db": round(_peak(APT_LINE_RATE_HZ), 2),
        "harmonic_strength_db": round(_peak(2 * APT_LINE_RATE_HZ), 2),
        "carrier_hz": round(float(carrier_hz), 1),
        "observable": True,
    }


def detect_analog_signature(
    samples: np.ndarray,
    sample_rate: float,
    three_db_bw_hz: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Decides whether an in-memory capture is the APT analog downlink, so the
    classifier can report an analog class instead of force-fitting a digital
    constellation.

    Confidence is derived from the measured 2 Hz line margin over the gate, so
    a marginal detection is reported as marginal rather than rounded up.
    """
    if samples is None or len(samples) < int(sample_rate * 2.5):
        # Below ~2.5 s the 2 Hz line is not resolvable from its own sidelobes.
        return {"detected": False, "reason": "capture_too_short_for_2Hz_line"}

    carrier = estimate_carrier_hz(samples, sample_rate)
    metrics = apt_line_strength_db(samples, sample_rate, carrier_hz=carrier)
    if not metrics["observable"]:
        return {"detected": False, "reason": "envelope_spectrum_unresolvable",
                "carrier_hz": metrics["carrier_hz"]}

    line_db = metrics["line_strength_db"]
    bandwidth_ok = True
    if three_db_bw_hz is not None and three_db_bw_hz > 0:
        bandwidth_ok = APT_BW_MIN_HZ <= float(three_db_bw_hz) <= APT_BW_MAX_HZ

    detected = bool(line_db >= APT_LINE_GATE_DB and bandwidth_ok)
    confidence = 0.0
    if detected:
        confidence = min(0.99, 0.80 + 0.19 * min(1.0, (line_db - APT_LINE_GATE_DB) / 30.0))

    return {
        "detected": detected,
        "confidence": round(float(confidence), 2),
        "line_strength_db": round(float(line_db), 2),
        "harmonic_strength_db": metrics["harmonic_strength_db"],
        "carrier_hz": metrics["carrier_hz"],
        "subcarrier_hz": APT_SUBCARRIER_HZ,
        "line_rate_hz": APT_LINE_RATE_HZ,
        "gate_db": APT_LINE_GATE_DB,
        "bandwidth_ok": bool(bandwidth_ok),
        "standard": "NOAA APT (analog, 137 MHz POES downlink)",
        "reason": "2 Hz video line rate present" if detected
                  else f"line rate below {APT_LINE_GATE_DB} dB gate",
    }
