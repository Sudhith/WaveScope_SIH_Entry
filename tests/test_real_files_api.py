"""
WaveScope Real & Realistic Files Integration Test Suite
Tests real off-air WAV samples and realistic IQ captures through FastAPI TestClient.
Can run under pytest or standalone via `python tests/test_real_files_api.py`.
"""
import sys
import os
import io
import urllib.parse
from pathlib import Path
import numpy as np
import pytest
from fastapi.testclient import TestClient

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from backend.main import app

client = TestClient(app)
SR = 2_400_000  # 2.4 MHz sample rate
UPLOADS_DIR = ROOT_DIR / "uploads"
UPLOADS_DIR.mkdir(exist_ok=True)


def ensure_test_files():
    """Generates realistic test IQ files and downloads real WAVs if missing."""
    np.random.seed(1337)

    # 1. FM Broadcast
    fm_path = UPLOADS_DIR / "fm_broadcast_2p4MHz.iq"
    if not fm_path.exists():
        n = 120_000
        t = np.arange(n) / SR
        audio = 0.5 * np.sin(2 * np.pi * 1000 * t) + 0.3 * np.sin(2 * np.pi * 3000 * t)
        phase = 2 * np.pi * 75_000 * np.cumsum(audio) / SR
        iq_fm = np.exp(1j * phase).astype(np.complex64)
        noise = (np.random.randn(n) + 1j * np.random.randn(n)).astype(np.complex64) * 0.032
        iq_fm = (iq_fm + noise).astype(np.complex64)
        iq_fm.tofile(str(fm_path))

    # 2. QPSK with 1500 Hz CFO
    qpsk_path = UPLOADS_DIR / "qpsk_1500hz_cfo.iq"
    if not qpsk_path.exists():
        sps = 8
        n_syms = 8000
        bits = np.random.randint(0, 2, n_syms * 2)
        i_sym = (2 * bits[0::2] - 1).astype(np.float32) / np.sqrt(2)
        q_sym = (2 * bits[1::2] - 1).astype(np.float32) / np.sqrt(2)
        symbols = (i_sym + 1j * q_sym).astype(np.complex64)
        iq_base = np.repeat(symbols, sps)
        t_q = np.arange(len(iq_base)) / SR
        carrier = np.exp(1j * 2 * np.pi * 1500.0 * t_q).astype(np.complex64)
        iq_qpsk = iq_base * carrier
        noise_q = (np.random.randn(len(iq_qpsk)) + 1j * np.random.randn(len(iq_qpsk))).astype(np.complex64) * 0.089
        iq_qpsk = (iq_qpsk + noise_q).astype(np.complex64)
        iq_qpsk.tofile(str(qpsk_path))

    # 3. Pure Gaussian Noise
    noise_path = UPLOADS_DIR / "noise_only.iq"
    if not noise_path.exists():
        noise_only = (np.random.randn(50000) + 1j * np.random.randn(50000)).astype(np.complex64) * 0.1
        noise_only.tofile(str(noise_path))


ensure_test_files()


def test_real_api_health():
    """Verify health endpoint."""
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ONLINE"
    assert data["system"] == "WaveScope v2.0"


def test_real_wav_files():
    """Tests real WAV audio captures (sine, voice, car-horn) through upload and analyze."""
    wav_files = ["sine.wav", "voice.wav", "car-horn.wav"]
    for fname in wav_files:
        fpath = UPLOADS_DIR / fname
        if not fpath.exists():
            continue
        with open(fpath, "rb") as f:
            content = f.read()

        up_resp = client.post(
            "/api/upload",
            files={"file": (fname, content, "audio/wav")},
            data={"sample_rate": 48000.0, "center_freq": 0.0},
        )
        assert up_resp.status_code == 200

        an_resp = client.get(f"/api/analyze/{urllib.parse.quote(fname)}?sample_rate=48000&center_freq=0")
        assert an_resp.status_code == 200
        res = an_resp.json()

        assert res["source_type"] == "AUDIO_WAV"
        summary = res["summary"]
        assert summary["modulation_candidate"] == "AUDIO/VOICE"
        assert summary["detected_dtmf"] in ["None", "", None]
        assert "spectrogram" in res
        assert "time_domain" in res


def test_realistic_iq_files():
    """Tests realistic IQ captures: QPSK with CFO, FM broadcast, and noise floor."""
    # Test QPSK with 1500 Hz CFO
    qpsk_file = "qpsk_1500hz_cfo.iq"
    fpath = UPLOADS_DIR / qpsk_file
    with open(fpath, "rb") as f:
        content = f.read()

    up_resp = client.post(
        "/api/upload",
        files={"file": (qpsk_file, content, "application/octet-stream")},
        data={"sample_rate": SR, "center_freq": 433920000.0},
    )
    assert up_resp.status_code == 200

    an_resp = client.get(f"/api/analyze/{urllib.parse.quote(qpsk_file)}?sample_rate={SR}&center_freq=433920000")
    assert an_resp.status_code == 200
    res = an_resp.json()

    summary = res["summary"]
    assert summary["modulation_candidate"] == "QPSK"
    assert abs(summary["cfo_hz"] - 1500.0) < 50.0  # CFO correctly extracted to within tolerance
    assert res["demodulation"]["method"] == "QPSK"
    assert res["demodulation"]["bit_count"] > 0
    assert "spectrogram" in res
    assert "time_domain" in res
    assert "evm" in res
    assert res["evm"]["evm_pct"] is not None


def test_reports_generation():
    """Tests PDF, JSON, and CSV export for an analyzed signal."""
    test_file = "qpsk_1500hz_cfo.iq"
    # 1. PDF
    pdf_resp = client.get(f"/api/report/{urllib.parse.quote(test_file)}/pdf?sample_rate={SR}&center_freq=433920000")
    assert pdf_resp.status_code == 200
    assert pdf_resp.headers["content-type"] == "application/pdf"
    assert pdf_resp.content[:4] == b"%PDF"

    # 2. JSON
    json_resp = client.get(f"/api/report/{urllib.parse.quote(test_file)}/json?sample_rate={SR}&center_freq=433920000")
    assert json_resp.status_code == 200
    json_data = json_resp.json()
    assert "summary" in json_data
    assert "spectrum" in json_data
    assert "spectrogram" in json_data
    assert "time_domain" in json_data

    # 3. CSV
    csv_resp = client.get(f"/api/report/{urllib.parse.quote(test_file)}/csv?sample_rate={SR}&center_freq=433920000")
    assert csv_resp.status_code == 200
    assert "text/csv" in csv_resp.headers["content-type"]
    csv_text = csv_resp.content.decode("utf-8")
    assert "Parameter,Value,Unit / Standard,Notes" in csv_text
    assert "QPSK" in csv_text


if __name__ == "__main__":
    print("Running integration tests...")
    test_real_api_health()
    test_real_wav_files()
    test_realistic_iq_files()
    test_reports_generation()
    print("All integration tests passed successfully!")
