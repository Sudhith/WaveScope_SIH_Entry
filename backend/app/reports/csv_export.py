"""
WaveScope Structured CSV Export Module
Exports the forensic parameter table as a machine-readable CSV file.
Satisfies the 'CSV/JSON Data Export' requirement of SIH26147.
"""

import csv
from typing import Dict, Any


def export_parameters_csv(
    analysis_result: Dict[str, Any],
    filename: str,
    output_csv_path: str,
) -> None:
    """
    Writes the summary signal parameter table to `output_csv_path`.
    """
    summary = analysis_result.get("summary", {})
    bw = analysis_result.get("bandwidth", {})
    cums = analysis_result.get("cumulants", {})
    demod = analysis_result.get("demodulation", {})
    fec = analysis_result.get("fec_identification", {})
    evm = analysis_result.get("evm", {})

    with open(output_csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Parameter", "Value", "Unit / Standard", "Notes"])
        writer.writerow(["Filename", filename, "N/A", "Input signal capture"])
        writer.writerow(["SHA-256", analysis_result.get("file_sha256", ""), "Cryptographic Hash", "Section 65B tamper evidence"])
        writer.writerow(["Modulation Candidate", summary.get("modulation_candidate", "UNKNOWN"), "Classification", f"Confidence: {summary.get('confidence', 0)*100:.1f}%"])
        writer.writerow(["Sample Rate", summary.get("sample_rate_hz", 0), "Hz", "Baseband sampling rate"])
        writer.writerow(["Analyzed Duration", summary.get("duration_s", 0), "Seconds", f"{summary.get('analyzed_samples', 0):,} of {summary.get('total_captured_samples', summary.get('analyzed_samples', 0)):,} captured samples ({summary.get('analysis_coverage_pct', 100.0):.1f}% coverage)"])
        writer.writerow(["Occupied Bandwidth (99%)", bw.get("obw_99_hz", summary.get("occupied_bandwidth_hz", 0)), "Hz", "ITU-R SM.328"])
        writer.writerow(["3-dB Bandwidth", bw.get("bw_3db_hz", 0), "Hz", "Half-power bandwidth"])
        writer.writerow(["Estimated SNR", summary.get("estimated_snr_db", 0), "dB", "Welch PSD min-stats"])
        writer.writerow(["Noise Floor", summary.get("noise_floor_dbm_hz", 0), "dBm/Hz", "Minimum statistics"])
        writer.writerow(["Carrier Frequency Offset (CFO)", summary.get("cfo_hz", 0), "Hz", "M-th power squaring"])
        writer.writerow(["EVM", evm.get("evm_pct", "N/A"), "%", "Constellation error vector magnitude"])
        writer.writerow(["Fourth-Order Cumulant kappa42", cums.get("kappa42", "N/A"), "Dimensionless", "HOC modulation invariant"])
        writer.writerow(["Circularity |C20|/C21", cums.get("circularity", "N/A"), "Dimensionless", "Rotation symmetry invariant"])
        writer.writerow(["Demodulation Slicer", demod.get("method", "N/A"), "Algorithm", f"Bits sliced: {demod.get('bit_count', 0)}"])
        writer.writerow(["Estimated Baud Rate", demod.get("estimated_baud_hz", 0), "Baud", "Transition autocorrelation"])
        writer.writerow(["Channel Coding (FEC)", summary.get("coding_standard", fec.get("standard_name", "UNCODED")), "Standard", f"Identified FEC: {summary.get('channel_coding', fec.get('identified_fec', 'NONE'))}"])
        writer.writerow(["Syndrome Error Rate", fec.get("syndrome_error_rate", "N/A"), "Ratio", "Parity check syndrome test"])
        if summary.get("detected_dtmf") and summary.get("detected_dtmf") != "None":
            writer.writerow(["DTMF Dialed Digits", summary.get("detected_dtmf"), "ITU-T Q.23", "Goertzel dual-tone filter"])
        if summary.get("detected_ctcss_tone") and summary.get("detected_ctcss_tone") != "None":
            writer.writerow(["CTCSS Squelch Tone", summary.get("detected_ctcss_tone"), "Hz", "Subaudible squelch filter"])
