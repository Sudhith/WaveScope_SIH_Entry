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
"""

import sys
import os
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
