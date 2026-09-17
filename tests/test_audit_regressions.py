"""
WaveScope Security & Correctness Regression Tests
Locks in the audit fixes:
1. Path traversal in /api/upload (filename '..\\evil.iq' must NOT escape uploads/)
2. Filename sanitization on every endpoint that resolves a stored file
3. ci16 auto-detection (was misdetected as cu8)
4. FM classification (was misclassified as QPSK at 0.95 confidence)
5. Low-SNR AMC: QPSK and 16-QAM separable at 0 dB (de-biased kappa42 rule)
6. Analysis coverage honesty for truncated (prefix-analyzed) captures
7. SNR estimator calibration (within tolerance of true SNR at 0-20 dB)
8. Analog-carrier identification: a real NOAA APT downlink must be reported as
   analog, never force-fitted to a digital constellation
9. WAV coverage honesty: a truncated audio/IQ WAV must not claim 100%
10. Forensic reports must survive a signal with no digital symbol timing
11. SNR unmeasurable must be reported as null + snr_measurable=false, never a
    fabricated 0.00 dB that is indistinguishable from a real 0 dB reading
12. No fabricated symbol rate: unidentified input (NOISE/UNKNOWN) must report
    estimated_baud_hz=None rather than a noise-autocorrelation figure
13. The offline dashboard must load with zero external network requests and
    must wire its report downloads even when plotting is unavailable
"""

import sys
import os
import wave as _wave
import numpy as np
import pytest
from pathlib import Path
from fastapi.testclient import TestClient

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from backend.main import app, safe_upload_name
from app.core.parsers.iq_parser import IQParser
from app.core.dsp.iq_analyzer import analyze_iq_signal
from app.core.dsp.spectral import compute_welch_psd, compute_power_metrics
from app.core.dsp.noise import estimate_noise_floor_min_stats, calculate_snr
from app.core.dsp.apt import detect_analog_signature
from app.core.dsp.demodulator import demodulate
from app.core.dsp.wav_analyzer import analyze_wav_signal
from app.reports.forensic_pdf import generate_forensic_pdf
from app.reports.forensic_txt import generate_forensic_txt
from dataset_tools.synthetic_generator import SyntheticSignalGenerator

client = TestClient(app)


# ---------------------------------------------------------------- Security

def test_safe_upload_name_strips_traversal():
    """Windows and POSIX traversal payloads must collapse to a safe basename."""
    assert safe_upload_name("..\\evil.iq") == "evil.iq"
    assert safe_upload_name("../../etc/passwd.wav") == "passwd.wav"
    # URL-encoded traversal arrives literally (Starlink decodes real separators
    # before this layer); the function must still yield a flat, separator-free name.
    cleaned = safe_upload_name("..%2F..%2Fsecret.bin")
    assert "/" not in cleaned and "\\" not in cleaned and ".." not in cleaned
    assert cleaned.endswith(".bin")
    assert safe_upload_name("") == "unnamed_capture.iq"
    # No uploaded name may contain a separator or parent reference
    for hostile in ["..\\x.iq", "a/b/c.iq", "....//y.wav", "\\\\srv\\share\\z.iq"]:
        cleaned = safe_upload_name(hostile)
        assert "/" not in cleaned and "\\" not in cleaned and ".." not in cleaned


def test_upload_path_traversal_is_neutralized(tmp_path):
    """The exact attack found in the audit: filename '..\\evil.iq' must land INSIDE uploads/."""
    gen = SyntheticSignalGenerator(sample_rate=1000000.0)
    sig, _ = gen.generate_bpsk(num_symbols=200, sps=8, snr_db=25.0)
    interleaved = np.empty(len(sig) * 2, dtype=np.float32)
    interleaved[0::2] = np.real(sig)
    interleaved[1::2] = np.imag(sig)

    resp = client.post(
        "/api/upload",
        files={"file": ("..\\evil_audit.iq", interleaved.tobytes(), "application/octet-stream")},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["filename"] == "evil_audit.iq"
    saved = Path(data["saved_path"])
    assert saved.parent.resolve() == (ROOT_DIR / "uploads").resolve() or saved.parent.name == "uploads"
    assert not (ROOT_DIR / "evil_audit.iq").exists()
    # cleanup
    saved.unlink(missing_ok=True)


def test_analyze_endpoint_rejects_traversal():
    """Stored-file resolution must never accept path separators."""
    resp = client.get("/api/analyze/..%5Cevil_audit.iq")
    assert resp.status_code in (400, 404)


# ---------------------------------------------------------------- Parser

def test_ci16_auto_detection_not_cu8():
    """A symmetric int16 IQ file must be detected as ci16_le, never as cu8."""
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    sig, _ = gen.generate_bpsk(num_symbols=2000, sps=8, snr_db=20.0)
    path = ROOT_DIR / "uploads" / "_regress_ci16.iq"
    SyntheticSignalGenerator.save_iq_file(str(path), sig, dtype="ci16_le")
    try:
        assert IQParser.infer_format(str(path)) == "ci16_le"
        iq, meta = IQParser.read_samples(str(path), dtype="auto")
        assert meta["format"] == "ci16_le"
        # Round-trip correlation: decoded signal must match the source
        corr = np.abs(np.vdot(sig[:1000], iq[:1000])) / (np.linalg.norm(sig[:1000]) * np.linalg.norm(iq[:1000]))
        assert corr > 0.95
    finally:
        path.unlink(missing_ok=True)


# ---------------------------------------------------------------- AMC fixes

def test_fm_not_classified_as_qpsk():
    """FM must be classified FM (x^2-line gate), not QPSK."""
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    sig, _ = gen.generate_fm(duration_s=0.1, snr_db=20.0)
    analysis = analyze_iq_signal(sig, sample_rate=2000000.0)
    assert analysis["summary"]["modulation_candidate"] == "FM"


def test_qpsk_vs_16qam_separable_at_0db():
    """De-biased kappa42 must keep QPSK and 16-QAM distinct at 0 dB (long capture)."""
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    np.random.seed(9)
    for mod, fn in [("QPSK", gen.generate_qpsk), ("16-QAM", gen.generate_16qam)]:
        hits = 0
        for _ in range(4):
            sig, _ = fn(num_symbols=8000, sps=8, snr_db=0.0)
            r = analyze_iq_signal(sig, sample_rate=2000000.0)
            if r["summary"]["modulation_candidate"] == mod:
                hits += 1
        assert hits >= 3, f"{mod} at 0 dB: only {hits}/4 correct"


def test_noise_only_not_reported_as_modulation():
    """Pure Gaussian noise must not be labeled as a real modulation."""
    np.random.seed(42)
    noise = ((np.random.randn(65536) + 1j * np.random.randn(65536)) * 0.1).astype(np.complex64)
    r = analyze_iq_signal(noise, sample_rate=2000000.0)
    assert r["summary"]["modulation_candidate"] in ("NOISE", "UNKNOWN")


# ---------------------------------------------------------------- SNR calibration

def test_snr_estimator_within_calibration_tolerance():
    """Total-power SNR must be honest within the documented bias envelope."""
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    np.random.seed(3)
    for true_snr, tol in [(0.0, 2.5), (10.0, 3.0), (20.0, 9.0)]:
        errs = []
        for _ in range(8):
            sig, _ = gen.generate_qpsk(num_symbols=1000, sps=8, snr_db=true_snr)
            pm = compute_power_metrics(sig)
            f, pdb, _ = compute_welch_psd(sig, 2e6, nperseg=1024)
            nf = estimate_noise_floor_min_stats(pdb)
            sm = calculate_snr(10.0 ** (pdb / 10.0), f, nf, total_power_linear=pm["p_mean_linear"])
            errs.append(sm["snr_db"] - true_snr)
        assert abs(np.mean(errs)) <= tol, f"SNR bias {np.mean(errs):+.2f} dB exceeds tolerance at {true_snr} dB"


# ---------------------------------------------------------------- Coverage honesty

def test_analysis_coverage_reported_for_truncated_capture():
    """Prefix-analyzed captures must report analyzed vs captured samples honestly."""
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    sig, _ = gen.generate_bpsk(num_symbols=50000, sps=8, snr_db=20.0)  # 400k samples
    r = analyze_iq_signal(sig[:200000], sample_rate=2000000.0, total_captured_samples=len(sig))
    s = r["summary"]
    assert s["analyzed_samples"] == 200000
    assert s["total_captured_samples"] == len(sig)
    assert s["analysis_coverage_pct"] == 50.0
    assert s["captured_duration_s"] > s["duration_s"]


def test_api_analysis_reports_coverage_for_large_file(tmp_path):
    """End-to-end: a file larger than the streaming cap reports partial coverage."""
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    sig, _ = gen.generate_bpsk(num_symbols=50000, sps=8, snr_db=20.0)  # 400k samples > 200k cap
    path = ROOT_DIR / "uploads" / "_regress_big.iq"
    SyntheticSignalGenerator.save_iq_file(str(path), sig, dtype="cf32_le")
    try:
        resp = client.get("/api/analyze/_regress_big.iq?sample_rate=2000000.0")
        assert resp.status_code == 200
        s = resp.json()["summary"]
        assert s["total_captured_samples"] == len(sig)
        assert s["analysis_coverage_pct"] < 100.0
    finally:
        path.unlink(missing_ok=True)


# --------------------------------------------- Analog signal report robustness

def test_reports_survive_analog_signal_without_symbol_timing(tmp_path):
    """
    Regression: an analog carrier (FM video/audio, NOAA APT, voice) gives the
    demodulator no digital symbol timing, so it returns estimated_baud_hz=None.
    Both forensic reporters divided that None, so the headline deliverable - the
    Section 65B report - returned HTTP 500 on real analog captures.
    """
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    sig, _ = gen.generate_fm(duration_s=0.25, snr_db=20.0)
    result = analyze_iq_signal(sig, sample_rate=2000000.0)

    demod = result["demodulation"]
    assert demod.get("estimated_baud_hz") is None, (
        "fixture no longer exercises the None-baud path (classifier said %r)"
        % result["summary"]["modulation_candidate"]
    )

    in_path = ROOT_DIR / "uploads" / "_regress_analog.iq"
    SyntheticSignalGenerator.save_iq_file(str(in_path), sig, dtype="cf32_le")
    pdf_path = tmp_path / "analog.pdf"
    txt_path = tmp_path / "analog.txt"
    try:
        generate_forensic_pdf(result, str(in_path), str(pdf_path))
        generate_forensic_txt(result, str(in_path), str(txt_path))
    finally:
        in_path.unlink(missing_ok=True)

    assert pdf_path.exists() and pdf_path.stat().st_size > 0
    text = txt_path.read_text()
    assert "N/A (no symbol timing recovered)" in text


# ------------------------------------------- Analog carrier identification


def _synthetic_apt(fs=62500.0, duration_s=10.0, snr_db=20.0,
                   carrier_hz=3000.0, seed=0):
    """
    Builds an APT-like capture: an AM carrier whose envelope carries an exact
    2.000 Hz video line rate, which is the physical invariant the detector uses.
    """
    n = int(fs * duration_s)
    t = np.arange(n) / fs
    video = 1.0 + 0.35 * np.cos(2 * np.pi * 2.0 * t)
    iq = (0.4 + video) * np.exp(2j * np.pi * carrier_hz * t)
    rng = np.random.default_rng(seed)
    power = float(np.mean(np.abs(iq) ** 2))
    sigma = np.sqrt(power / (10.0 ** (snr_db / 10.0))) / np.sqrt(2.0)
    iq = iq + rng.normal(0, sigma, n) + 1j * rng.normal(0, sigma, n)
    return iq.astype(np.complex64), fs


def test_analog_apt_capture_is_classified_as_analog_not_digital():
    """
    A real NOAA APT capture was reported as "16-QAM, confidence 0.91" while the
    same report admitted no digital payload. The 2 Hz video line rate is a hard
    physical invariant, so the analog class must win.
    """
    iq, fs = _synthetic_apt()
    sig = detect_analog_signature(iq, fs)
    assert sig["detected"] is True
    assert sig["line_strength_db"] > sig["gate_db"]

    result = analyze_iq_signal(iq, sample_rate=fs)
    summary = result["summary"]
    assert summary["modulation_candidate"] == "ANALOG-APT"
    assert summary["modulation_candidate"] not in ("16-QAM", "64-QAM", "QPSK", "BPSK")
    assert summary["analog_standard"].startswith("NOAA APT")
    # ...and the verdict must be internally consistent with the payload stage.
    assert summary["coding_standard"].startswith("Uncoded")


def test_digital_and_fm_signals_are_never_flagged_as_analog():
    """
    False-positive guard for the APT line-rate gate. Measured envelope line
    strength is <= 7.2 dB for every digital/FM control against an 18 dB gate, so
    the detector must never capture the benchmark it would otherwise corrupt.
    """
    fs = 200000.0
    gen = SyntheticSignalGenerator(sample_rate=fs)
    cases = []
    for name, fn in (("BPSK", gen.generate_bpsk), ("QPSK", gen.generate_qpsk),
                     ("16-QAM", gen.generate_16qam)):
        for snr_db in (0.0, 10.0, 20.0):
            sig, _ = fn(num_symbols=250000, sps=8, snr_db=snr_db)
            cases.append((f"{name}@{snr_db:g}dB", sig))
    for snr_db in (0.0, 10.0, 20.0):
        sig, _ = gen.generate_fm(duration_s=10.0, snr_db=snr_db)
        cases.append((f"FM@{snr_db:g}dB", sig))

    for label, sig in cases:
        sig_info = detect_analog_signature(sig, fs)
        assert sig_info["detected"] is False, f"{label} was misrouted to analog"
        assert sig_info.get("line_strength_db", 0.0) < sig_info["gate_db"]


def test_short_capture_cannot_claim_a_line_rate_measurement():
    """Below ~2.5 s the 2 Hz line is unresolvable, so the detector must abstain
    rather than guess from sidelobe leakage."""
    iq, fs = _synthetic_apt(duration_s=1.0)
    sig = detect_analog_signature(iq, fs)
    assert sig["detected"] is False
    assert sig["reason"] == "capture_too_short_for_2Hz_line"


# ------------------------------------------- Demodulator branch dispatch


def test_qam_label_reaches_the_qam_branch_not_the_am_stub():
    """
    Regression: "AM" is a substring of "16-QAM"/"64-QAM", so the original
    substring test in the AM/ASK stub swallowed every QAM label. The real QAM
    branch below was unreachable dead code, QAM captures were told the *AM/ASK*
    demodulator was unimplemented, and the stub returned estimated_baud_hz=None,
    which the forensic reporters then divided - HTTP 500 on any QAM capture.
    """
    fs, baud = 200000.0, 10000.0
    rng = np.random.default_rng(5)
    symbols = rng.integers(0, 16, 4000)
    i = (symbols % 4) * 2.0 - 3.0
    q = (symbols // 4) * 2.0 - 3.0
    base = np.repeat((i + 1j * q).astype(np.complex64), int(fs / baud))
    sig = (base / np.sqrt(10.0) + 0.01 * (rng.normal(size=len(base))
                                        + 1j * rng.normal(size=len(base)))).astype(np.complex64)

    for label in ("16-QAM", "64-QAM"):
        res = demodulate(corrected_iq=sig, modulation=label, sample_rate=fs, noise_variance=None)
        assert "AM/ASK" not in res["note"], f"{label} was swallowed by the AM/ASK stub"
        assert "equalization" in res["note"]
        assert res["estimated_baud_hz"] is not None
        assert abs(res["estimated_baud_hz"] - baud) / baud < 0.25


def test_am_label_still_reaches_the_am_stub():
    """The token fix must not stop genuine AM/SSB from hitting its own branch."""
    iq = (np.random.default_rng(6).normal(size=8192)
          + 1j * np.random.default_rng(7).normal(size=8192)).astype(np.complex64)
    for label in ("AM", "SSB", "DSB", "ASK"):
        res = demodulate(corrected_iq=iq, modulation=label, sample_rate=2000000.0,
                         noise_variance=None)
        assert "AM/ASK" in res["note"]
        assert res["estimated_baud_hz"] is None


def test_analog_label_never_reports_a_symbol_rate():
    """An analog carrier has no symbol clock; a baud figure would be fabricated."""
    iq = (np.random.default_rng(8).normal(size=8192)
          + 1j * np.random.default_rng(9).normal(size=8192)).astype(np.complex64)
    res = demodulate(corrected_iq=iq, modulation="ANALOG-APT", sample_rate=2000000.0,
                     noise_variance=None)
    assert res["method"] == "ANALOG"
    assert res["estimated_baud_hz"] is None
    assert res["bit_count"] == 0


# ------------------------------------------------------- WAV coverage honesty


def test_wav_iq_capture_reports_honest_coverage(tmp_path):
    """
    The 30 s forensic default truncates long captures. On the WAV path this
    previously reported analysis_coverage_pct = 100.0 for a 549 s satellite
    pass that was only 5.5% analysed - the most dangerous possible direction
    for a coverage claim.
    """
    sr, duration = 8000, 40.0
    n = int(sr * duration)
    rng = np.random.default_rng(3)
    # Two independent channels: power parity + near-zero correlation is what
    # marks a stereo WAV as an SDR I/Q capture.
    stereo = np.stack([rng.normal(0, 3000, n), rng.normal(0, 3000, n)], axis=1)
    path = tmp_path / "truncated_iq.wav"
    with _wave.open(str(path), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(sr)
        handle.writeframes(stereo.astype(np.int16).tobytes())

    result = analyze_wav_signal(str(path), max_duration_s=30.0)
    summary = result["summary"]
    assert summary["total_captured_samples"] == n
    assert summary["captured_duration_s"] > summary["duration_s"]
    assert summary["analysis_coverage_pct"] < 100.0
    assert abs(summary["analysis_coverage_pct"] - 75.0) < 0.5


def test_wav_audio_capture_reports_honest_coverage(tmp_path):
    """The plain audio branch must report coverage too, not just the I/Q branch."""
    sr, duration = 8000, 40.0
    n = int(sr * duration)
    t = np.arange(n) / sr
    tone = (0.4 * np.sin(2 * np.pi * 440.0 * t) * 32767).astype(np.int16)
    path = tmp_path / "truncated_audio.wav"
    with _wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(sr)
        handle.writeframes(tone.tobytes())

    result = analyze_wav_signal(str(path), max_duration_s=30.0)
    summary = result["summary"]
    assert result["source_type"] == "AUDIO_WAV"
    assert summary["total_captured_samples"] == n
    assert abs(summary["analysis_coverage_pct"] - 75.0) < 0.5


def test_snr_unmeasurable_is_null_not_zero():
    """
    A noise-only capture has no signal power above the noise floor, so SNR is
    UNMEASURABLE. The estimator must signal that with an explicit None plus a
    validity flag. It previously returned 0.0, which rendered as "Estimated SNR
    : +0.00 dB" in the court report - a fabricated measurement that a reader
    could not distinguish from a genuine 0 dB reading.
    """
    from app.core.dsp.noise import calculate_snr

    psd = np.full(1024, 1e-12)
    freqs = np.linspace(0.0, 1e6, 1024)
    metrics = calculate_snr(psd, freqs, noise_floor_db=-120.0, total_power_linear=1e-12)

    assert metrics["snr_db"] is None
    assert metrics["snr_measurable"] is False


def test_analyzer_flags_unmeasurable_snr_end_to_end():
    """The honesty flag must survive into the summary the API returns."""
    from app.core.dsp.iq_analyzer import analyze_iq_signal

    zeros = np.zeros(8192, dtype=np.complex64)
    summary = analyze_iq_signal(zeros, sample_rate=1e6)["summary"]

    assert summary["estimated_snr_db"] is None
    assert summary["snr_measurable"] is False


def test_no_fabricated_baud_rate_for_unidentified_input():
    """
    Symbol timing is meaningless without a classified modulation. The timing
    estimator runs happily on noise autocorrelation and returned a plausible
    "285.71 kBd" for a noise-only capture while the same record said
    "Demodulation Method: UNSUPPORTED" and "Bits Sliced: 0".
    """
    from app.core.dsp.demodulator import demodulate

    rng = np.random.default_rng(7)
    noise = (rng.standard_normal(20000) + 1j * rng.standard_normal(20000)).astype(np.complex64)
    for label in ("NOISE", "UNKNOWN"):
        result = demodulate(noise, modulation=label, sample_rate=2e6)
        assert result["estimated_baud_hz"] is None, f"{label} fabricated a baud rate"
        assert result["estimated_sps"] is None
        assert result["bit_count"] == 0


def test_classified_digital_modulation_still_reports_symbol_rate():
    """The honesty fix must not remove real measurements: a classified digital
    signal keeps its symbol-timing figure."""
    from app.core.dsp.demodulator import demodulate

    rng = np.random.default_rng(11)
    n, sps = 20000, 8
    bits = rng.integers(0, 2, n // sps)
    symbols = (2 * bits - 1).astype(np.complex64)
    shaped = np.repeat(symbols, sps)
    shaped = shaped + (0.05 * (rng.standard_normal(shaped.size) + 1j * rng.standard_normal(shaped.size))).astype(np.complex64)

    result = demodulate(shaped, modulation="BPSK", sample_rate=sps * 1000.0)
    assert result["bit_count"] > 0
    assert result["estimated_baud_hz"] is not None


def test_dashboard_has_zero_external_dependencies():
    """
    The PRD calls air-gapped operation "non-negotiable" and the dashboard header
    reads "AIR-GAPPED SOVEREIGN ENGINE" - yet the page loaded Plotly from
    cdn.plot.ly. On the target machine that fetch fails, every chart dies and the
    four report downloads were left unwired. The dashboard must reference nothing
    off-host.
    """
    import re

    index = (ROOT_DIR / "backend" / "app" / "static" / "index.html").read_text(encoding="utf-8")

    # Any remote URL (script src, link href, fetch target) is a hard failure.
    remote = re.findall(r'(?:src|href)\s*=\s*["\'](https?:)?//[^"\']+', index)
    assert not remote, f"dashboard references external resources: {remote}"
    assert "cdn.plot.ly" not in index
    assert "//" not in index.replace("http://127.0.0.1", "") or "http:" not in index

    # The bundler-free local plotter must be present and version-pinned to the page.
    assert "/static/plots.js" in index
    assert (ROOT_DIR / "backend" / "app" / "static" / "plots.js").is_file()


def test_dashboard_wires_report_downloads_before_plotting():
    """
    Report downloads are the primary deliverable; charts are presentational. The
    export wiring must therefore execute before any plotting can throw, so a
    chart failure can never deprive the examiner of the Section 65B report.
    """
    index = (ROOT_DIR / "backend" / "app" / "static" / "index.html").read_text(encoding="utf-8")

    wire_at = index.index("wireExportButtons(filename, sr, fc, iqFormatChoice);")
    plot_at = index.index("WSPlots.")
    assert wire_at < plot_at, "report downloads are wired after plotting begins"

    # And the plotting itself must be inside a guard.
    assert "catch (plotErr)" in index
