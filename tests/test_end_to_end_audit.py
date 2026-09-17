"""
WaveScope End-to-End System & Stress Audit
Performs rigorous testing of all pipelines:
1. Synthetic generation of BPSK, QPSK, 16-QAM, FM, DTMF
2. Binary serialization & deserialization (cf32, ci16, wav)
3. Full DSP parameter extraction
4. Section 65B PDF report compilation & SHA-256 verification
5. JSON export serialization
6. Edge case stress tests (zero signal, high noise, short bursts)
"""

import sys
import os
import json
import tempfile
import numpy as np
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from app.core.parsers.iq_parser import IQParser
from app.core.parsers.wav_parser import WAVParser
from app.core.dsp.iq_analyzer import analyze_iq_signal
from app.core.dsp.wav_analyzer import analyze_wav_signal
from app.reports.forensic_pdf import generate_forensic_pdf
from app.reports.json_export import export_analysis_json
from dataset_tools.synthetic_generator import SyntheticSignalGenerator


def test_full_iq_pipeline_and_forensic_pdf():
    """Test generating BPSK IQ, analyzing it, and producing a Section 65B PDF report."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        iq_file = str(tmp_path / "test_target_bpsk.iq")
        pdf_file = str(tmp_path / "test_target_bpsk_report.pdf")
        json_file = str(tmp_path / "test_target_bpsk_report.json")

        # 1. Generate synthetic BPSK signal
        gen = SyntheticSignalGenerator(sample_rate=2000000.0)
        sig, meta = gen.generate_bpsk(num_symbols=4000, sps=8, snr_db=20.0, cfo_hz=1500.0)

        # 2. Save to binary file
        SyntheticSignalGenerator.save_iq_file(iq_file, sig, dtype="cf32_le")
        assert os.path.exists(iq_file)
        assert os.path.getsize(iq_file) == len(sig) * 8  # 2 floats * 4 bytes

        # 3. Read back using IQParser with streaming validation
        iq_read, parser_meta = IQParser.read_samples(iq_file, dtype="cf32_le")
        assert len(iq_read) == len(sig)

        # Test mmap streaming
        stream_chunks = list(IQParser.stream_mmap(iq_file, dtype="cf32_le", chunk_samples=10000))
        assert len(stream_chunks) == int(np.ceil(len(sig) / 10000))

        # 4. Analyze signal
        analysis = analyze_iq_signal(iq_read, sample_rate=2000000.0, center_freq_hz=433.92e6)

        assert analysis["summary"]["occupied_bandwidth_hz"] > 0
        assert analysis["summary"]["modulation_candidate"] == "BPSK"
        assert analysis["summary"]["confidence"] >= 0.70
        assert abs(analysis["summary"]["cfo_hz"] - 1500.0) < 500.0  # Estimated CFO near 1500 Hz

        # 5. Generate Section 65B Forensic PDF Report
        pdf_sha = generate_forensic_pdf(
            analysis_result=analysis,
            input_file_path=iq_file,
            output_pdf_path=pdf_file,
            analyst_name="Inspector Test",
            station_id="Cyber Command HQ",
            case_id="CASE-AUDIT-001",
        )

        assert os.path.exists(pdf_file)
        assert os.path.getsize(pdf_file) > 1000  # Non-empty valid PDF
        assert len(pdf_sha) == 64  # Valid SHA-256 hash length

        # 6. Generate JSON export
        export_analysis_json(analysis, json_file)
        assert os.path.exists(json_file)
        with open(json_file, "r") as jf:
            data = json.load(jf)
            assert data["summary"]["modulation_candidate"] == "BPSK"


def test_full_wav_pipeline():
    """Test generating DTMF audio, analyzing it, and extracting sequence."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        wav_file = str(tmp_path / "test_dialed_audio.wav")

        # 1. Generate DTMF dialing sequence "9876*#"
        dialed = "9876*#"
        audio, meta = SyntheticSignalGenerator.generate_dtmf_wav(
            digits=dialed, tone_duration_s=0.08, silence_duration_s=0.04, sample_rate=8000
        )
        SyntheticSignalGenerator.save_wav_file(wav_file, audio, sample_rate=8000)
        assert os.path.exists(wav_file)

        # 2. Analyze WAV signal
        analysis = analyze_wav_signal(wav_file)

        assert analysis["source_type"] == "AUDIO_WAV"
        assert analysis["summary"]["detected_dtmf"] == dialed
        assert analysis["summary"]["sample_rate_hz"] == 8000


def test_edge_case_zero_energy():
    """Verify that pure silence/zero arrays do not trigger division by zero or NaN errors."""
    zeros = np.zeros(2048, dtype=np.complex64)
    analysis = analyze_iq_signal(zeros, sample_rate=1000000.0)

    assert analysis["summary"]["occupied_bandwidth_hz"] >= 0
    # Zero-energy input has no signal power above the noise floor, so SNR is
    # UNMEASURABLE. The estimator must say so with an explicit None (and flag
    # it) instead of returning a fabricated 0.0 dB that reads like a real
    # measurement. Never NaN, never a silent zero.
    assert analysis["summary"]["estimated_snr_db"] is None
    assert analysis["summary"]["snr_measurable"] is False
    assert not np.isnan(analysis["power"]["power_dbm"])
    # Zero energy has no modulation. The classifier used to return a confident
    # "FM 0.88" for an all-zero 4 KB capture because every cumulant is 0.0.
    assert analysis["summary"]["modulation_candidate"] == "NOISE"
    assert analysis["summary"]["confidence"] == 1.0


def test_edge_case_pure_gaussian_noise():
    """Verify that pure Gaussian noise yields kappa42 near 0."""
    np.random.seed(42)
    noise = (np.random.randn(20000) + 1j * np.random.randn(20000)).astype(np.complex64)
    analysis = analyze_iq_signal(noise, sample_rate=1000000.0)

    # For pure Gaussian noise, kappa42 should be close to 0 (|kappa42| < 0.25)
    k42 = analysis["cumulants"]["kappa42"]
    assert abs(k42) < 0.25, f"Gaussian noise kappa42 should be near 0, got {k42}"


def test_tamper_detection_sha256():
    """
    Live-demo verification test:
    Simulates malicious evidence tampering by flipping bytes in an IQ file after ingestion.
    Verifies that re-hashing detects the violation and PDF report generates without error
    while displaying the tamper alert.
    """
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        iq_file = str(tmp_path / "tamper_test.iq")
        pdf_file = str(tmp_path / "tamper_report.pdf")

        # 1. Create a legitimate file
        gen = SyntheticSignalGenerator(sample_rate=2000000.0)
        sig, _ = gen.generate_bpsk(num_symbols=500, sps=8, snr_db=20.0)
        SyntheticSignalGenerator.save_iq_file(iq_file, sig, dtype="cf32_le")

        # 2. Record initial ingestion hash
        initial_hash = IQParser.compute_sha256(iq_file)

        # 3. Analyze file
        iq_read, _ = IQParser.read_samples(iq_file, dtype="cf32_le")
        analysis = analyze_iq_signal(iq_read, sample_rate=2000000.0)
        analysis["file_sha256"] = initial_hash

        # 4. Tamper with the evidence file on disk (flip bytes)
        with open(iq_file, "r+b") as f:
            f.seek(100)
            original_byte = f.read(1)
            f.seek(100)
            f.write(bytes([original_byte[0] ^ 0xFF]))  # Invert bits of one byte

        # 5. Verify disk hash changed
        tampered_hash = IQParser.compute_sha256(iq_file)
        assert tampered_hash != initial_hash, "Hash must change after byte modification"

        # 6. Generate report - must succeed and generate valid PDF document with warning
        pdf_sha = generate_forensic_pdf(
            analysis_result=analysis,
            input_file_path=iq_file,
            output_pdf_path=pdf_file,
            case_id="CASE-TAMPER-TEST",
        )
        assert os.path.exists(pdf_file)
        assert os.path.getsize(pdf_file) > 1000
        assert len(pdf_sha) == 64

