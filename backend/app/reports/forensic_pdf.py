"""
WaveScope Section 65B Forensic PDF Report Generator
Produces court-admissible forensic documentation compliant with the Indian Evidence Act.
Embeds cryptographic SHA-256 integrity hashes, operator custody details, and spectral plots.
"""

import io
import os
import html
import hashlib
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Headless backend for thread-safe rendering
import matplotlib.pyplot as plt
import numpy as np

from .integrity import verify_evidence_integrity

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
    Preformatted,
    PageBreak,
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
    ingestion_sha256, current_disk_sha256, is_intact = verify_evidence_integrity(
        analysis_result, input_file_path
    )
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

    story.append(Spacer(1, 0.15 * inch))

    # 3. Extracted Physical Parameters Table
    summary = analysis_result.get("summary", {})
    analyzed = summary.get("analyzed_samples", summary.get("total_samples", 0))
    total_captured = summary.get("total_captured_samples", analyzed)
    coverage_pct = summary.get("analysis_coverage_pct", 100.0)
    coverage_note = (
        f"Analysis coverage: {analyzed:,} of {total_captured:,} captured samples "
        f"({coverage_pct:.1f}%) — DSP analyzed the first {summary.get('duration_s', 0):.3f} s "
        f"of a {summary.get('captured_duration_s', summary.get('duration_s', 0)):.3f} s capture."
        if coverage_pct < 100.0
        else "Analysis coverage: 100.0% of captured samples."
    )
    # A null estimated_snr_db is a validity signal, not a measurement: the
    # estimator returns None when no signal power rises above the noise floor
    # (noise-only captures). Rendering that as "0.00 dB" once made an
    # unmeasurable reading indistinguishable from a real 0 dB reading.
    _snr = summary.get("estimated_snr_db")
    snr_str = f"{_snr:.2f} dB" if _snr is not None else "N/A (unmeasurable)"
    bw = analysis_result.get("bandwidth", {})
    power = analysis_result.get("power", {})
    cums = analysis_result.get("cumulants", {})
    demod = analysis_result.get("demodulation", {})
    fec = analysis_result.get("fec_identification", {})
    payload = analysis_result.get("payload", {})
    evm = analysis_result.get("evm", {})

    # Analog audio has no RF carrier, symbol clock or thermal-noise reference.
    # Report it with audio-native labels rather than RF rows that would print
    # physically meaningless zeros into a court record.
    is_audio = analysis_result.get("source_type") == "AUDIO_WAV"

    story.append(Paragraph(
        "<b>1. PHYSICAL &amp; AUDIO BASEBAND PARAMETERS</b>" if is_audio
        else "<b>1. PHYSICAL &amp; RADIO FREQUENCY PARAMETERS</b>",
        styles["Heading3"],
    ))

    param_data = [
        ["Parameter", "Extracted Value", "Parameter", "Extracted Value"],
    ]
    if is_audio:
        param_data += [
            ["Source Format", "WAV analog baseband", "Sample Rate", f"{summary.get('sample_rate_hz', 0) / 1e3:.2f} kS/s"],
            ["Channels / Resolution", f"{summary.get('channels', 'N/A')} ch @ {summary.get('bits_per_sample', 'N/A')}-bit PCM", "Analyzed Samples", f"{summary.get('total_samples', 0):,} real"]
            ,["Peak Audio Frequency", f"{summary.get('peak_freq_hz', 0) / 1e3:.3f} kHz", "Zero-Crossing Rate", f"{summary.get('zero_crossing_rate', 0):.4f}"],
            ["Estimated SNR", "N/A - no thermal-noise reference for analog audio", "Occupied Bandwidth (99%)", f"{bw.get('obw_99_hz', summary.get('occupied_bandwidth_hz', 0)) / 1e3:.2f} kHz"],
            ["RMS Level", f"{power.get('dbfs_rms', 0):.2f} dBFS" if power.get('dbfs_rms') is not None else "N/A", "Peak Level", f"{power.get('dbfs_peak', 0):.2f} dBFS" if power.get('dbfs_peak') is not None else "N/A"],
            ["Transmission Duration", f"{summary.get('duration_s', 0):.4f} seconds", "Classification Conf.", f"{summary.get('confidence', 0)*100:.1f}%"],
        ]
    else:
        param_data += [
            ["Center Frequency", f"{summary.get('center_freq_hz', 0) / 1e6:.4f} MHz", "Sample Rate", f"{summary.get('sample_rate_hz', 0) / 1e6:.3f} MS/s"],
            ["Occupied Bandwidth (99%)", f"{bw.get('obw_99_hz', summary.get('occupied_bandwidth_hz', 0)) / 1e3:.2f} kHz", "3-dB Bandwidth", f"{bw.get('bw_3db_hz', 0) / 1e3:.2f} kHz"],
            ["Estimated SNR", snr_str, "Thermal Noise Floor", f"{summary.get('noise_floor_dbm_hz', 0):.2f} dBm/Hz"],
            ["Carrier Freq Offset (CFO)", f"{summary.get('cfo_hz', 0):+.2f} Hz", "RMS Signal Power", f"{power.get('power_dbm', 0):.2f} dBm"],
            ["Transmission Duration", f"{summary.get('duration_s', 0):.4f} seconds", "Total Analyzed Samples", f"{summary.get('total_samples', 0):,}"],
            ["Modulation Candidate", f"{summary.get('modulation_candidate', 'UNKNOWN')}", "Classification Conf.", f"{summary.get('confidence', 0)*100:.1f}%"],
        ]
    param_data.append(["Analysis Coverage", coverage_note, "", ""])
    if summary.get("analog_standard"):
        param_data.append([
            "Analog Identification", str(summary.get("analog_standard")),
            "Line-Rate Evidence",
            f"2.000 Hz @ {summary.get('analog_line_strength_db')} dB",
        ])

    param_table = Table(param_data, colWidths=[4.2 * cm, 4.3 * cm, 4.2 * cm, 4.3 * cm])
    param_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f2a4a")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafd")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#ccd5e0")),
        ("PADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(param_table)
    story.append(Spacer(1, 0.12 * inch))

    # 4. Signal Quality, Modulation Invariants & EVM Table
    story.append(Paragraph(
        "<b>2. AUDIO SIGNAL QUALITY</b>" if is_audio
        else "<b>2. SIGNAL QUALITY, MODULATION INVARIANTS &amp; EVM</b>",
        styles["Heading3"],
    ))
    evm_str = f"{evm.get('evm_pct'):.2f}% ({evm.get('evm_db'):.1f} dB)" if evm.get("evm_pct") is not None else "N/A"
    # The demodulator returns estimated_baud_hz=None (and bit_count=0) whenever no
    # digital symbol timing could be recovered - e.g. analog video/audio carriers,
    # or a slicer failure. Report that honestly instead of dividing None.
    baud_hz = demod.get("estimated_baud_hz")
    baud_str = f"{baud_hz / 1e3:.2f} kBd" if baud_hz is not None else "N/A (no symbol timing)"
    bit_count_str = f"{demod.get('bit_count') or 0:,} bits"
    baud_slice_str = (
        f"{bit_count_str} at ~{baud_hz / 1e3:.1f} kBd"
        if baud_hz is not None
        else f"{bit_count_str} (no symbol timing recovered)"
    )
    if is_audio:
        quality_data = [
            ["Quality Metric", "Value", "Quality Metric", "Value"],
            ["Modulation Class", f"{summary.get('modulation_candidate', 'AUDIO/VOICE')}", "Classification Basis", "Audio baseband (no RF demod)"],
            ["Bits Sliced", "N/A - analog baseband", "Estimated Symbol Rate", "N/A - no symbol clock"],
            ["Channel Coding (FEC)", "N/A - audio carries no code", "Error Vector Mag (EVM)", "N/A - no constellation"],
            ["Crest Factor", f"{power.get('crest_factor_db', 'N/A')} dB", "Zero-Crossing Rate", f"{summary.get('zero_crossing_rate', 'N/A')}"],
        ]
    else:
        quality_data = [
            ["Quality Metric", "Value", "Quality Metric", "Value"],
            ["Fourth-Order Cumulant κ42", f"{cums.get('kappa42', 'N/A')}", "Circularity |C20|/C21", f"{cums.get('circularity', 'N/A')}"],
            ["PAPR (Linear / dB)", f"{cums.get('papr_linear', 'N/A')} ({cums.get('papr_db', 'N/A')} dB)", "Envelope Kurtosis", f"{cums.get('kurtosis_amp', 'N/A')}"],
            ["Error Vector Mag (EVM)", evm_str, "Demodulation Slicer", f"{demod.get('method', 'N/A')}"],
            ["Estimated Symbol Rate", baud_str, "Total Bits Sliced", bit_count_str],
            ["Channel Coding (FEC)", f"{summary.get('coding_standard', fec.get('standard_name', 'UNCODED'))[:26]}", "Syndrome Error Rate", f"{fec.get('syndrome_error_rate', 'N/A')}"],
        ]
    if not is_audio:
        inter_status = summary.get("interleaving_status") or analysis_result.get("interleaving", {}).get("status", "NOT_DETECTED")
        inter_family = summary.get("interleaving_family") or analysis_result.get("interleaving", {}).get("family", "NONE")
        quality_data.append(["Interleaver Signature", f"{inter_family} ({inter_status})", "Amplitude CV (Ring)", f"{cums.get('amplitude_cv', 'N/A')}"])
    if summary.get("detected_dtmf") and summary.get("detected_dtmf") != "None":
        quality_data.append(["Dialed DTMF Digits", summary["detected_dtmf"], "CTCSS Tone", summary.get("detected_ctcss_tone", "None")])

    quality_table = Table(quality_data, colWidths=[4.2 * cm, 4.3 * cm, 4.2 * cm, 4.3 * cm])
    quality_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f2a4a")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafd")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#ccd5e0")),
        ("PADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(quality_table)
    story.append(Spacer(1, 0.12 * inch))

    # 5. Embedded Dual Visualizations (Welch PSD + Constellation side-by-side)
    story.append(Paragraph("<b>3. DUAL-DOMAIN SIGNAL VISUALIZATIONS</b>", styles["Heading3"]))

    spectrum = analysis_result.get("spectrum", {})
    constellation = analysis_result.get("constellation", {})

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.3), dpi=150)
    fig.set_facecolor("#ffffff")

    # Left: PSD
    if "frequencies_hz" in spectrum and "psd_db" in spectrum:
        freqs_khz = np.array(spectrum["frequencies_hz"]) / 1e3
        psd_db = np.array(spectrum["psd_db"])
        ax1.plot(freqs_khz, psd_db, color="#00aa44", lw=0.9)
        ax1.set_facecolor("#111822")
        ax1.set_title("Welch PSD Spectrum", fontsize=8, fontweight="bold")
        ax1.set_xlabel("Frequency Offset (kHz)", fontsize=7)
        ax1.set_ylabel("Power (dBm/Hz)", fontsize=7)
        ax1.tick_params(labelsize=6)
        ax1.grid(True, color="#334455", linestyle=":", alpha=0.6)

    # Right: Constellation or Time Domain
    if constellation and constellation.get("i"):
        ax2.scatter(constellation["i"], constellation["q"], s=2, color="#0088cc", alpha=0.5)
        ax2.set_facecolor("#111822")
        ax2.set_title("De-Rotated Constellation", fontsize=8, fontweight="bold")
        ax2.set_xlabel("In-Phase (I)", fontsize=7)
        ax2.set_ylabel("Quadrature (Q)", fontsize=7)
        ax2.tick_params(labelsize=6)
        ax2.grid(True, color="#334455", linestyle=":", alpha=0.6)
    else:
        td = analysis_result.get("time_domain", {})
        if td and td.get("time_us"):
            ax2.plot(td["time_us"], td.get("i", []), color="#0088cc", lw=0.8, label="I(t)")
            ax2.plot(td["time_us"], td.get("q", []), color="#cc8800", lw=0.8, label="Q(t)")
            ax2.set_facecolor("#111822")
            ax2.set_title("Time-Domain Waveform", fontsize=8, fontweight="bold")
            ax2.set_xlabel("Time (µs)", fontsize=7)
            ax2.set_ylabel("Amplitude", fontsize=7)
            ax2.tick_params(labelsize=6)
            ax2.legend(fontsize=6, loc="upper right")

    plt.tight_layout()
    img_buf = io.BytesIO()
    plt.savefig(img_buf, format="png", bbox_inches="tight")
    plt.close(fig)
    img_buf.seek(0)

    story.append(RLImage(img_buf, width=17 * cm, height=5.2 * cm))
    story.append(Spacer(1, 0.15 * inch))

    # Page break for Payload, Hexdump & Legal Attestation
    story.append(PageBreak())

    # 6. Demodulated Bitstream & Telemetry Payload
    story.append(Paragraph(
        "<b>4. AUDIO PAYLOAD &amp; BASEBAND ANALYSIS</b>" if is_audio
        else "<b>4. DEMODULATED BITSTREAM &amp; TELEMETRY PAYLOAD</b>",
        styles["Heading3"],
    ))

    det_msg = payload.get("detected_message") or summary.get("detected_message") or "No ASCII message extracted"
    entropy_val = payload.get("shannon_entropy", 0.0)
    entropy_desc = payload.get("entropy_assessment", "N/A")
    sync_words = payload.get("sync_words", [])

    esc_msg = html.escape(str(det_msg))
    esc_desc = html.escape(str(entropy_desc))
    interleaving = analysis_result.get("interleaving", {})
    inter_status = interleaving.get("status") or summary.get("interleaving_status", "NOT_DETECTED")
    inter_family = interleaving.get("family") or summary.get("interleaving_family", "NONE")
    inter_params = interleaving.get("parameters", {})
    inter_details = f"{inter_family} ({inter_status})"
    if inter_params:
        p_str = ", ".join(f"{k}={v}" for k, v in inter_params.items())
        inter_details += f" [{p_str}]"
    esc_inter = html.escape(inter_details)

    if is_audio:
        payload_summary_html = (
            f"<b>Detected Audio Content:</b> <font color='#006622'><b>{esc_msg}</b></font><br/>"
            f"<b>Shannon Information Entropy:</b> N/A - no bitstream exists for analog audio<br/>"
            f"<b>Demodulated Bit Slices:</b> N/A - analog baseband carries no digital bits<br/>"
            f"<b>Interleaver Analysis:</b> N/A - no coded bitstream to permute<br/>"
        )
    else:
        payload_summary_html = (
            f"<b>Extracted Plaintext / Telemetry:</b> <font color='#006622'><b>{esc_msg}</b></font><br/>"
            f"<b>Shannon Information Entropy:</b> {entropy_val:.2f} bits/byte ({esc_desc})<br/>"
            f"<b>Demodulated Bit Slices:</b> {baud_slice_str}<br/>"
            f"<b>Interleaver Analysis:</b> {esc_inter}<br/>"
        )
    story.append(Paragraph(payload_summary_html, styles["Normal"]))
    story.append(Spacer(1, 0.08 * inch))

    if sync_words:
        sync_data = [["Marker Name", "Protocol / Standard", "Type", "Bit Offset"]]
        for sw in sync_words[:4]:
            sync_data.append([sw.get("name", ""), sw.get("standard", ""), sw.get("type", ""), str(sw.get("bit_offset", ""))])
        sync_table = Table(sync_data, colWidths=[5.5 * cm, 5.5 * cm, 3.5 * cm, 2.5 * cm])
        sync_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f2a4a")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 7.5),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#ccd5e0")),
            ("PADDING", (0, 0), (-1, -1), 2.5),
        ]))
        story.append(sync_table)
        story.append(Spacer(1, 0.08 * inch))

    # Wireshark-Style Hexdump Box
    hexdump = payload.get("hexdump")
    if hexdump and hexdump != "No bits available":
        story.append(Paragraph("<b>Wireshark-Style Hexadecimal & ASCII Payload Dump:</b>", styles["Normal"]))
        story.append(Spacer(1, 0.04 * inch))
        hex_style = ParagraphStyle(
            "HexPre",
            fontName="Courier",
            fontSize=6.5,
            leading=8.5,
            textColor=colors.HexColor("#112233"),
        )
        # Limit to first 12 lines for layout balance
        hex_lines = hexdump.strip().split("\n")[:12]
        story.append(Preformatted("\n".join(hex_lines), hex_style))
        story.append(Spacer(1, 0.15 * inch))

    # 7. Section 65B Statutory Declaration
    story.append(Paragraph("<b>5. SECTION 65B(4) CERTIFICATION RECORD</b>", styles["Heading3"]))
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
    story.append(Spacer(1, 0.2 * inch))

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
