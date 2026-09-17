"""
WaveScope FastAPI Endpoint Integration Test
Verifies HTTP endpoints for upload, analysis, and Section 65B PDF generation.
"""

import sys
import os
import io
import tempfile
import numpy as np
from pathlib import Path
from fastapi.testclient import TestClient

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from backend.main import app
from dataset_tools.synthetic_generator import SyntheticSignalGenerator

client = TestClient(app)


def test_api_health():
    """Verify health endpoint."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ONLINE"
    assert data["mode"] == "AIR_GAPPED_READY"


def test_api_upload_and_analyze_iq():
    """Test full web flow: upload IQ -> analyze -> download PDF."""
    # 1. Generate in-memory BPSK signal
    gen = SyntheticSignalGenerator(sample_rate=1000000.0)
    sig, _ = gen.generate_bpsk(num_symbols=1000, sps=8, snr_db=25.0)

    # Convert to cf32 bytes
    interleaved = np.empty(len(sig) * 2, dtype=np.float32)
    interleaved[0::2] = np.real(sig)
    interleaved[1::2] = np.imag(sig)
    file_bytes = interleaved.tobytes()

    # 2. Upload file via HTTP POST
    upload_resp = client.post(
        "/api/upload",
        files={"file": ("test_api_bpsk.iq", file_bytes, "application/octet-stream")},
        data={"sample_rate": 1000000.0, "center_freq": 433.92e6},
    )
    assert upload_resp.status_code == 200
    upload_data = upload_resp.json()
    assert upload_data["filename"] == "test_api_bpsk.iq"
    assert len(upload_data["sha256"]) == 64

    # 3. Trigger Analysis via HTTP GET
    analyze_resp = client.get("/api/analyze/test_api_bpsk.iq?sample_rate=1000000.0&center_freq=433.92e6")
    assert analyze_resp.status_code == 200
    analysis = analyze_resp.json()
    assert analysis["summary"]["modulation_candidate"] == "BPSK"
    assert analysis["summary"]["occupied_bandwidth_hz"] > 0

    # 4. Request Forensic PDF Report via HTTP GET
    pdf_resp = client.get("/api/report/test_api_bpsk.iq/pdf?sample_rate=1000000.0&center_freq=433.92e6")
    assert pdf_resp.status_code == 200
    assert pdf_resp.headers["content-type"] == "application/pdf"
    assert len(pdf_resp.content) > 1000  # Non-empty valid PDF bytes

    # 5. Request Forensic Text Docket via HTTP GET
    txt_resp = client.get("/api/report/test_api_bpsk.iq/txt?sample_rate=1000000.0&center_freq=433.92e6")
    assert txt_resp.status_code == 200
    assert "text/plain" in txt_resp.headers["content-type"]
    assert "SECTION 65B INDIAN EVIDENCE ACT" in txt_resp.text
    assert "Modulation Class       : BPSK" in txt_resp.text

    # 6. Request JSON and CSV Exports
    json_resp = client.get("/api/report/test_api_bpsk.iq/json?sample_rate=1000000.0&center_freq=433.92e6")
    assert json_resp.status_code == 200
    assert json_resp.headers["content-type"] == "application/json"

    csv_resp = client.get("/api/report/test_api_bpsk.iq/csv?sample_rate=1000000.0&center_freq=433.92e6")
    assert csv_resp.status_code == 200
    assert "text/csv" in csv_resp.headers["content-type"]
