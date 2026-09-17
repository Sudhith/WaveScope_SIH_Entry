"""
WaveScope Signal Ingestion Intelligence & Validation Test Suite
Verifies:
1. Rejection of unsupported file types (.pdf, .exe, .txt) with HTTP 400.
2. Rejection of 0-byte files with HTTP 400.
3. Rejection of sub-minimum files (<16 bytes) with HTTP 400.
4. Rejection of corrupt WAV headers with HTTP 400.
5. Filename metadata regex extraction (SDRSharp, GQRX, HackRF, RTL-SDR).
6. End-to-end auto-detection of format, sample rate, and center frequency without user input.
"""

import sys
import numpy as np
from pathlib import Path
from fastapi.testclient import TestClient

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from backend.main import app
from app.core.parsers.iq_parser import IQParser
from dataset_tools.synthetic_generator import SyntheticSignalGenerator

client = TestClient(app)


def test_filename_metadata_extraction():
    """Verify regex extraction from various SDR naming conventions."""
    # 1. SDRSharp naming
    meta1 = IQParser.infer_filename_metadata("SDRSharp_20200210_074503Z_249095068Hz_IQ_UHF-FO.wav")
    assert meta1["center_freq_hz"] == 249095068.0

    # 2. GQRX naming: gqrx_YYYYMMDD_HHMMSS_centerfreq_samplerate_fc.raw
    meta2 = IQParser.infer_filename_metadata("gqrx_20230501_120000_433920000_2000000_fc.raw")
    assert meta2["center_freq_hz"] == 433920000.0
    assert meta2["sample_rate_hz"] == 2000000.0

    # 3. Frequency & Sample rate tags
    meta3 = IQParser.infer_filename_metadata("capture_433.92MHz_2MSPS.iq")
    assert meta3["center_freq_hz"] == 433920000.0
    assert meta3["sample_rate_hz"] == 2000000.0

    # 4. kHz and kSPS
    meta4 = IQParser.infer_filename_metadata("signal_915MHz_250kSPS.raw")
    assert meta4["center_freq_hz"] == 915000000.0
    assert meta4["sample_rate_hz"] == 250000.0

    # 5. FM broadcast
    meta5 = IQParser.infer_filename_metadata("station_101.1MHz.wav")
    assert meta5["center_freq_hz"] == 101100000.0


def test_reject_unsupported_file_extension():
    """Verify that non-RF/audio formats (.pdf, .exe, .docx) are rejected with HTTP 400."""
    # Test .pdf
    resp = client.post(
        "/api/upload",
        files={"file": ("malicious_or_wrong.pdf", b"%PDF-1.4 dummy content", "application/pdf")},
    )
    assert resp.status_code == 400
    assert "Unsupported file format '.pdf'" in resp.json()["detail"]

    # Test .exe
    resp = client.post(
        "/api/upload",
        files={"file": ("virus.exe", b"MZ\x90\x00\x03\x00\x00\x00", "application/x-dosexec")},
    )
    assert resp.status_code == 400
    assert "Unsupported file format '.exe'" in resp.json()["detail"]


def test_reject_zero_byte_file():
    """Verify that 0-byte empty files are rejected with HTTP 400."""
    resp = client.post(
        "/api/upload",
        files={"file": ("empty_capture.iq", b"", "application/octet-stream")},
    )
    assert resp.status_code == 400
    assert "Uploaded file is empty (0 bytes)" in resp.json()["detail"]


def test_reject_sub_minimum_file():
    """Verify that files with fewer than 16 bytes are rejected with HTTP 400."""
    resp = client.post(
        "/api/upload",
        files={"file": ("tiny.iq", b"\x01\x02\x03\x04", "application/octet-stream")},
    )
    assert resp.status_code == 400
    assert "too small" in resp.json()["detail"]


def test_reject_corrupt_wav_file():
    """Verify that invalid WAV files (e.g. non-RIFF) are rejected with HTTP 400."""
    corrupt_wav_bytes = b"NOT_A_RIFF_HEADER_JUST_RANDOM_TEXT_FOR_TESTING"
    resp = client.post(
        "/api/upload",
        files={"file": ("corrupt_audio.wav", corrupt_wav_bytes, "audio/wav")},
    )
    assert resp.status_code == 400
    assert "corrupt WAV" in resp.json()["detail"] or "RIFF" in resp.json()["detail"]


def test_end_to_end_auto_detection():
    """
    Test uploading a capture with metadata in the filename WITHOUT providing
    explicit sample rate, center frequency, or IQ format.
    The system should auto-detect everything and succeed.
    """
    gen = SyntheticSignalGenerator(sample_rate=2000000.0)
    sig, _ = gen.generate_bpsk(num_symbols=500, sps=8, snr_db=25.0)

    # Interleave cf32
    interleaved = np.empty(len(sig) * 2, dtype=np.float32)
    interleaved[0::2] = np.real(sig)
    interleaved[1::2] = np.imag(sig)
    file_bytes = interleaved.tobytes()

    # Filename encodes fc=433.92MHz, sr=2MSPS
    fn = "auto_detect_433.92MHz_2MSPS.iq"

    # Upload without explicit sample_rate or center_freq
    up_resp = client.post(
        "/api/upload",
        files={"file": (fn, file_bytes, "application/octet-stream")},
    )
    assert up_resp.status_code == 200
    up_data = up_resp.json()
    assert up_data["detected_format"] == "cf32_le"
    assert up_data["sample_rate_hz"] == 2000000.0
    assert up_data["center_freq_hz"] == 433920000.0

    # Analyze without passing parameters (triggers server-side auto-resolution)
    an_resp = client.get(f"/api/analyze/{fn}")
    assert an_resp.status_code == 200
    an_data = an_resp.json()
    assert an_data["summary"]["sample_rate_hz"] == 2000000.0
    assert an_data["summary"]["center_freq_hz"] == 433920000.0
    assert an_data["summary"]["modulation_candidate"] == "BPSK"

    # Verify report downloads also work with auto-resolution
    pdf_resp = client.get(f"/api/report/{fn}/pdf")
    assert pdf_resp.status_code == 200

    json_resp = client.get(f"/api/report/{fn}/json")
    assert json_resp.status_code == 200

    csv_resp = client.get(f"/api/report/{fn}/csv")
    assert csv_resp.status_code == 200
