"""
WaveScope Section 65B Forensic Text Docket Generator
Produces human-readable, court-admissible forensic text transcripts.
Suitable for command-line analysts, plain-text auditing, and case docket filing.
"""

import os
import hashlib
from datetime import datetime
from typing import Dict, Any
from pathlib import Path

from .integrity import verify_evidence_integrity


def generate_forensic_txt(
    analysis_result: Dict[str, Any],
    input_file_path: str,
    output_txt_path: str,
    analyst_name: str = "Forensic Signal Intelligence Examiner",
    station_id: str = "Cyber & Telecom Forensics Cell, Ministry of Home Affairs",
    case_id: str = "CASE-2026-SIH-001",
) -> str:
    """
    Generates a structured, human-readable forensic text docket.
    Returns the SHA-256 checksum of the generated text docket.
    """
    summary = analysis_result.get("summary", {})
    bw = analysis_result.get("bandwidth", {})
    power = analysis_result.get("power", {})
    cums = analysis_result.get("cumulants", {})
    demod = analysis_result.get("demodulation", {})
    fec = analysis_result.get("fec_identification", {})
    payload = analysis_result.get("payload", {})
    evm = analysis_result.get("evm", {})

    # Integrity verification (shared Section 65B check — single owner in integrity.py)
    ingestion_sha256, current_disk_sha256, is_intact = verify_evidence_integrity(
        analysis_result, input_file_path
    )
    integrity_status = "CRYPTOGRAPHICALLY INTACT [MATCH]" if is_intact else "INTEGRITY VIOLATED [TAMPERED]"
    file_size_bytes = os.path.getsize(input_file_path) if os.path.exists(input_file_path) else 0

    lines = []
    lines.append("=" * 80)
    lines.append("                    WAVESCOPE FORENSIC ELECTRONIC RECORD")
    lines.append("     SECTION 65B INDIAN EVIDENCE ACT / BHARATIYA SAKSHYA ADHINIYAM (BSA 2023)")
    lines.append("               CONFIDENTIAL // FOR OFFICIAL LAW ENFORCEMENT USE ONLY")
    lines.append("=" * 80)
    lines.append("")

    # Section 1: Chain of Custody
    lines.append("1. EVIDENCE RECORD & CHAIN OF CUSTODY")
    lines.append("-" * 80)
    lines.append(f"Case Identifier        : {case_id}")
    lines.append(f"Evidence Filename      : {Path(input_file_path).name}")
    lines.append(f"File Size on Disk      : {file_size_bytes:,} bytes ({file_size_bytes / (1024*1024):.2f} MB)")
    lines.append(f"SHA-256 Tamper Seal    : {ingestion_sha256}")
    lines.append(f"Integrity Status       : {integrity_status}")
    lines.append(f"Analysis Timestamp     : {datetime.now().strftime('%d-%b-%Y %H:%M:%S IST')}")
    lines.append(f"Examiner               : {analyst_name}")
    lines.append(f"Station / Unit         : {station_id}")
    lines.append("")

    # Section 2: Modulation Classification
    lines.append("2. AUTOMATED MODULATION CLASSIFICATION (AMC)  [Physics-First Cumulant Engine v3: exact AWGN de-biasing + x2-line FM gate]")
    lines.append("-" * 80)
    mod_name = summary.get("modulation_candidate", "UNKNOWN")
    conf_pct = f"{summary.get('confidence', 0.0) * 100:.1f}%"
    lines.append(f"Modulation Class       : {mod_name}")
    lines.append(f"Classification Engine  : Higher-Order Cumulants (HOC) + M-th Power Harmonic Analysis")
    lines.append(f"Classification Conf.   : {conf_pct}")
    cfo = summary.get("cfo_hz", 0.0)
    lines.append(f"Carrier Offset (CFO)   : {cfo:+.2f} Hz (M-th Power Squaring)")
    lines.append(f"Channel Coding (FEC)   : {summary.get('coding_standard', fec.get('standard_name', 'UNCODED'))}")
    if fec.get("is_standard_code"):
        lines.append(f"Code Rate / Constraint : Rate {fec.get('code_rate')}, K={fec.get('constraint_length')}")
        lines.append(f"Syndrome Error Rate    : {fec.get('syndrome_error_rate', 0.0) * 100:.2f}%")
    if summary.get("interleaving_status"):
        lines.append(f"Interleaving Status    : {summary.get('interleaving_status')} ({summary.get('interleaving_family', 'NONE')})")
    lines.append("")

    # Section 3: Physical & RF Parameters
    lines.append("3. RADIO FREQUENCY & SPECTRAL PARAMETERS")
    lines.append("-" * 80)
    sr = summary.get("sample_rate_hz", 0.0)
    fc = summary.get("center_freq_hz", 0.0)
    dur = summary.get("duration_s", 0.0)
    tot_samp = summary.get("total_samples", 0)
    obw_hz = bw.get("obw_99_hz", summary.get("occupied_bandwidth_hz", 0.0))
    bw3_hz = bw.get("bw_3db_hz", 0.0)
    snr = summary.get("estimated_snr_db", 0.0)
    nf = summary.get("noise_floor_dbm_hz", 0.0)
    papr_db = cums.get("papr_db", 0.0)
    papr_lin = cums.get("papr_linear", 0.0)
    k42 = cums.get("kappa42", 0.0)
    circ = cums.get("circularity", 0.0)

    lines.append(f"Sampling Rate          : {sr:,.0f} Hz ({sr / 1e6:.3f} MS/s)")
    lines.append(f"Center Frequency       : {fc / 1e6:.4f} MHz ({fc:,.0f} Hz)")
    lines.append(f"Transmission Duration  : {dur:.4f} seconds ({tot_samp:,} complex samples)")
    analyzed = summary.get("analyzed_samples", summary.get("total_samples", 0))
    total_captured = summary.get("total_captured_samples", analyzed)
    coverage_pct = summary.get("analysis_coverage_pct", 100.0)
    if coverage_pct < 100.0:
        lines.append(f"Analysis Coverage      : {analyzed:,} of {total_captured:,} captured samples ({coverage_pct:.1f}%) - DSP analyzed the first {dur:.3f} s of a {summary.get('captured_duration_s', dur):.3f} s capture")
    lines.append(f"Occupied Bandwidth 99% : {obw_hz / 1e3:.2f} kHz (ITU-R SM.328 Standard)")
    lines.append(f"Half-Power Bandwidth   : {bw3_hz / 1e3:.2f} kHz (3-dB Cutoff)")
    lines.append(f"Estimated SNR          : {snr:+.2f} dB (Welch Minimum Statistics)")
    lines.append(f"Receiver Noise Floor   : {nf:.2f} dBm/Hz")
    lines.append(f"Peak-to-Average (PAPR) : {papr_db:.2f} dB ({papr_lin:.2f} linear)")
    lines.append(f"Fourth-Order Cumulant  : kappa42 = {k42:.4f}")
    lines.append(f"Second-Order Circularity: |C20|/C21 = {circ:.4f} (Rotational Invariant)")
    
    if evm.get("evm_pct") is not None:
        lines.append(f"Actual EVM             : {evm['evm_pct']:.2f}% ({evm.get('evm_db', 0):.1f} dB relative to ideal constellation)")
    else:
        lines.append(f"Actual EVM             : N/A")

    if summary.get("detected_dtmf") and summary.get("detected_dtmf") != "None":
        lines.append(f"Dialed DTMF Digits     : {summary['detected_dtmf']} (ITU-T Q.23 Goertzel)")
    if summary.get("detected_ctcss_tone") and summary.get("detected_ctcss_tone") != "None":
        lines.append(f"CTCSS Squelch Tone     : {summary['detected_ctcss_tone']} Hz")
    lines.append("")

    # Section 4: Demodulation & Payload
    lines.append("4. DEMODULATED BITSTREAM & TELEMETRY PAYLOAD")
    lines.append("-" * 80)
    demod_method = demod.get("method", "N/A")
    bits_count = demod.get("bit_count", 0)
    baud_rate = demod.get("estimated_baud_hz", 0.0)
    entropy = payload.get("shannon_entropy", 0.0)
    entropy_assess = payload.get("entropy_assessment", "N/A")
    det_msg = payload.get("detected_message") or summary.get("detected_message") or "None"

    lines.append(f"Demodulation Method    : {demod_method}")
    lines.append(f"Bits Sliced            : {bits_count:,} bits")
    lines.append(f"Estimated Baud Rate    : {baud_rate / 1e3:.2f} kBd ({baud_rate:,.0f} Baud)")
    lines.append(f"Shannon Bit Entropy    : {entropy:.2f} bits/byte ({entropy_assess})")
    lines.append(f"Extracted Text Message : {det_msg}")

    sync_words = payload.get("sync_words", [])
    if sync_words:
        lines.append(f"Detected Frame Markers :")
        for sw in sync_words:
            lines.append(f"  - {sw.get('name')} [{sw.get('standard')}] at bit offset {sw.get('bit_offset')}")
    else:
        lines.append(f"Detected Frame Markers : None")
    lines.append("")

    # Section 5: Hex Dump
    hexdump = payload.get("hexdump")
    if hexdump and hexdump != "No bits available":
        lines.append("WIRESHARK-STYLE HEXADECIMAL & ASCII PAYLOAD DUMP:")
        lines.append("-" * 80)
        lines.append(hexdump)
        lines.append("")

    # Section 6: Statutory Certificate
    lines.append("5. SECTION 65B(4) STATUTORY ATTESTATION RECORD")
    lines.append("-" * 80)
    lines.append("This document constitutes the official technical record prepared for certification")
    lines.append("under Section 65B(4) of the Indian Evidence Act, 1872 (now Bharatiya Sakshya Adhiniyam,")
    lines.append("2023). The undersigned examiner certifies that:")
    lines.append("(a) The electronic computer processing system operated properly during analysis.")
    lines.append("(b) The record was generated during regular forensic examinations.")
    lines.append("(c) The input evidence file was ingested in read-only mode without alteration.")
    lines.append("(d) Cryptographic SHA-256 hash was verified prior to producing this record.")
    lines.append("")
    lines.append("Examiner Signature     : _____________________________________________")
    lines.append(f"Examiner Name          : {analyst_name}")
    lines.append("Designation & Seal     : Forensic Examiner, Government of India")
    lines.append("=" * 80)

    content = "\n".join(lines) + "\n"
    with open(output_txt_path, "w", encoding="utf-8") as f:
        f.write(content)

    with open(output_txt_path, "rb") as f:
        txt_sha = hashlib.sha256(f.read()).hexdigest()

    return txt_sha
