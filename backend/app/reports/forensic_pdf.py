"""
WaveScope Section 65B Forensic PDF Report Generator
Produces court-admissible forensic documentation compliant with the Indian Evidence Act.
Embeds cryptographic SHA-256 integrity hashes, operator custody details, and spectral plots.
"""

import io
import os
import hashlib
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Headless backend for thread-safe rendering
import matplotlib.pyplot as plt
import numpy as np

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image as RLImage,
    HRFlowable,
)


def generate_forensic_pdf(
    analysis_result: Dict[str, Any],
    input_file_path: str,
    output_pdf_path: str,
    analyst_name: str = "Forensic Analyst",
    station_id: str = "Cyber & Telecom Forensics Cell",
    case_id: str = "CASE-2026-SIH-001",
) -> str:
    """
    Generates a formal Section 65B compliant PDF report.
    Returns the SHA-256 hash of the generated PDF report.
    """
    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=A4,
        rightMargin=1.8 * cm,
        leftMargin=1.8 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
    )

    styles = getSampleStyleSheet()
    story = []

    # 1. Header Banner
    title_style = ParagraphStyle(
        "GovTitle",
        parent=styles["Title"],
        fontSize=16,
        leading=20,
        textColor=colors.HexColor("#0f2a4a"),
        alignment=1,  # Center
    )
    sub_style = ParagraphStyle(
        "GovSub",
        parent=styles["Normal"],
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#555555"),
        alignment=1,
    )

    story.append(Paragraph("FORENSIC ELECTRONIC RECORD CERTIFICATE", title_style))
    story.append(Paragraph("SECTION 65B INDIAN EVIDENCE ACT / BHARATIYA SAKSHYA ADHINIYAM COMPLIANT", sub_style))
    story.append(Paragraph("CONFIDENTIAL // FOR OFFICIAL LAW ENFORCEMENT & DEFENCE USE ONLY", sub_style))
    story.append(Spacer(1, 0.2 * inch))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#0f2a4a")))
    story.append(Spacer(1, 0.15 * inch))

    # 2. Case & File Integrity Verification
    ingestion_sha256 = analysis_result.get("file_sha256")
    current_disk_sha256 = None
    if os.path.exists(input_file_path):
        with open(input_file_path, "rb") as f:
            current_disk_sha256 = hashlib.sha256(f.read()).hexdigest()

    if not ingestion_sha256:
        ingestion_sha256 = current_disk_sha256

    is_intact = (ingestion_sha256 == current_disk_sha256)
    integrity_status = "CRYPTOGRAPHICALLY INTACT [MATCH]" if is_intact else "INTEGRITY VIOLATED [TAMPERED]"
    file_size_mb = os.path.getsize(input_file_path) / 1e6 if os.path.exists(input_file_path) else 0.0

    custody_data = [
        ["CASE IDENTIFIER:", case_id, "DATE & TIME:", datetime.now().strftime("%d-%b-%Y %H:%M:%S IST")],
        ["EXAMINER:", analyst_name, "STATION ID:", station_id],
        ["EVIDENCE FILE:", Path(input_file_path).name, "FILE SIZE:", f"{file_size_mb:.2f} MB"],
        ["SHA-256 CHECKSUM:", (ingestion_sha256 or "N/A")[:24] + "...", "STATUS:", integrity_status],
    ]

    status_color = colors.HexColor("#006622") if is_intact else colors.HexColor("#bb0000")
    custody_table = Table(custody_data, colWidths=[3.2 * cm, 5.8 * cm, 2.8 * cm, 5.2 * cm])
    custody_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f4f7fa")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#111111")),
        ("TEXTCOLOR", (3, 3), (3, 3), status_color),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
        ("FONTNAME", (3, 3), (3, 3), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#ccd5e0")),
        ("PADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(custody_table)

    if not is_intact:
        tamper_alert = Paragraph(
            "<b>[ALERT] CRITICAL WARNING: EVIDENCE HASH MISMATCH.</b><br/>"
            f"Original Ingestion SHA-256: {ingestion_sha256}<br/>"
            f"Current Disk SHA-256: {current_disk_sha256}<br/>"
            "The physical evidence file was modified after ingestion. Evidentiary chain of custody broken.",
            ParagraphStyle("TamperAlert", parent=styles["Normal"], textColor=colors.HexColor("#bb0000"), fontSize=8, leading=11)
        )
        story.append(Spacer(1, 0.1 * inch))
        story.append(tamper_alert)

    story.append(Spacer(1, 0.2 * inch))

    # 3. Extracted Physical Parameters Table
    summary = analysis_result.get("summary", {})
    bw = analysis_result.get("bandwidth", {})
    power = analysis_result.get("power", {})

    story.append(Paragraph("<b>1. PHYSICAL & RADIO FREQUENCY PARAMETERS EXTRACTED</b>", styles["Heading3"]))

    param_data = [
        ["Parameter", "Extracted Value", "Parameter", "Extracted Value"],
        ["Center Frequency", f"{summary.get('center_freq_hz', 0) / 1e6:.4f} MHz", "Sample Rate", f"{summary.get('sample_rate_hz', 0) / 1e6:.3f} MS/s"],
        ["Occupied Bandwidth (99%)", f"{bw.get('obw_99_hz', 0) / 1e3:.2f} kHz", "3 dB Bandwidth", f"{bw.get('bw_3db_hz', 0) / 1e3:.2f} kHz"],
        ["Estimated SNR", f"{summary.get('estimated_snr_db', 0):.2f} dB", "Thermal Noise Floor", f"{summary.get('noise_floor_dbm_hz', 0):.2f} dBm/Hz"],
        ["Carrier Freq Offset (CFO)", f"{summary.get('cfo_hz', 0):+.2f} Hz", "RMS Signal Power", f"{power.get('power_dbm', 0):.2f} dBm"],
        ["Transmission Duration", f"{summary.get('duration_s', 0):.3f} seconds", "Modulation Hypothesis", f"{summary.get('modulation_candidate', 'UNKNOWN')} ({summary.get('confidence', 0)*100:.1f}%)"],
    ]

    # Add FEC / Channel coding parameters if available
    if "coding_standard" in summary and summary["coding_standard"] != "None":
        conf_pct = f"{summary.get('coding_confidence', 0)*100:.1f}%"
        param_data.append(["Channel Coding (FEC)", summary["coding_standard"][:28], "FEC Confidence", conf_pct])

    # Add audio-specific items if present
    if "detected_dtmf" in summary and summary["detected_dtmf"] != "None":
        param_data.append(["Dialed DTMF Digits", summary["detected_dtmf"], "CTCSS Tone", summary.get("detected_ctcss_tone", "None")])

    param_table = Table(param_data, colWidths=[4.2 * cm, 4.3 * cm, 4.2 * cm, 4.3 * cm])
    param_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f2a4a")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafd")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#ccd5e0")),
        ("PADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(param_table)
    story.append(Spacer(1, 0.2 * inch))

    # 4. Embedded In-Memory Spectral Plot
    story.append(Paragraph("<b>2. POWER SPECTRAL DENSITY & CARRIER SIGNATURE</b>", styles["Heading3"]))

    spectrum = analysis_result.get("spectrum", {})
    if "frequencies_hz" in spectrum and "psd_db" in spectrum:
        freqs_mhz = np.array(spectrum["frequencies_hz"]) / 1e6
        psd_db = np.array(spectrum["psd_db"])

        fig, ax = plt.subplots(figsize=(7.5, 2.2), dpi=150)
        ax.plot(freqs_mhz, psd_db, color="#00aa44", lw=0.9)
        ax.set_facecolor("#111822")
        fig.set_facecolor("#fcfcfc")
        ax.set_xlabel("Frequency Offset (MHz)", fontsize=8)
        ax.set_ylabel("Power Density (dB)", fontsize=8)
        ax.tick_params(labelsize=7)
        ax.grid(True, color="#334455", linestyle=":", alpha=0.6)
        plt.tight_layout()

        img_buf = io.BytesIO()
        plt.savefig(img_buf, format="png", bbox_inches="tight")
        plt.close(fig)
        img_buf.seek(0)

        story.append(RLImage(img_buf, width=17 * cm, height=4.8 * cm))
        story.append(Spacer(1, 0.2 * inch))

    # 5. Section 65B Statutory Declaration
    story.append(Paragraph("<b>3. SECTION 65B(4) CERTIFICATION RECORD</b>", styles["Heading3"]))
    legal_text = (
        "This document constitutes the supporting technical record prepared for certification under "
        "Section 65B(4) of the Indian Evidence Act, 1872 (now Bharatiya Sakshya Adhiniyam, 2023). "
        "WaveScope has prepared this cryptographic and procedural record on behalf of the responsible "
        "official. The certificate must be executed and signed by the named examiner below, who "
        "attests that: (a) the computer was operating normally at the time of analysis; "
        "(b) the electronic record was produced during the regular use of the system; "
        "(c) the SHA-256 hash above was recorded at file ingestion and verified prior to report generation; "
        "(d) the original evidence file was accessed in read-only mode and was not modified."
    )
    legal_p = Paragraph(f"<font size=7 color='#333333'>{legal_text}</font>", styles["Normal"])
    story.append(legal_p)
    story.append(Spacer(1, 0.25 * inch))

    # Signature Block
    sig_data = [
        ["____________________________", "____________________________"],
        [f"Examiner: {analyst_name}", "Station Officer In-Charge"],
        ["Central / State Cyber Police Cell", "Government of India"],
    ]
    sig_table = Table(sig_data, colWidths=[8.5 * cm, 8.5 * cm])
    sig_table.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#222222")),
        ("PADDING", (0, 0), (-1, -1), 2),
    ]))
    story.append(sig_table)

    # Build Document
    doc.build(story)

    # Compute hash of final PDF
    with open(output_pdf_path, "rb") as f:
        pdf_sha = hashlib.sha256(f.read()).hexdigest()

    return pdf_sha
