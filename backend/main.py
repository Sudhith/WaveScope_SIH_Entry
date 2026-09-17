import os
import sys
import shutil
import hashlib
from pathlib import Path
from typing import Optional

# Ensure backend directory is in Python path for root or local execution
BACKEND_DIR = Path(__file__).resolve().parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from app.core.parsers.iq_parser import IQParser
from app.core.dsp.iq_analyzer import analyze_iq_signal
from app.core.dsp.wav_analyzer import analyze_wav_signal
from app.reports.forensic_pdf import generate_forensic_pdf
from app.reports.json_export import export_analysis_json

app = FastAPI(
    title="WaveScope — Automated IQ & WAV Signal Analyzer",
    description="Government-grade signal intelligence & forensic analysis engine (SIH26147).",
    version="2.0.0",
)

# Enable CORS for frontend dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path("uploads")
OUTPUT_DIR = Path("reports_output")
STATIC_DIR = Path(__file__).resolve().parent / "app" / "static"

UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

@app.get("/", include_in_schema=False)
def serve_dashboard():
    """Serves the interactive standalone dashboard at root."""
    index_file = STATIC_DIR / "index.html"
    if index_file.exists():
        return FileResponse(str(index_file))
    return {"message": "WaveScope API online. Visit /docs for Swagger UI."}


@app.get("/api/health")
def health_check():
    return {"status": "ONLINE", "system": "WaveScope v2.0", "mode": "AIR_GAPPED_READY"}


@app.post("/api/upload")
async def upload_file(
    file: UploadFile = File(...),
    sample_rate: float = Form(2000000.0),
    center_freq: float = Form(0.0),
):
    """
    Accepts raw .iq, .wav, or binary captures, hashes with SHA-256, and stores in uploads.
    """
    file_path = UPLOAD_DIR / file.filename
    sha = hashlib.sha256()

    with open(file_path, "wb") as f:
        while chunk := await file.read(1024 * 1024):  # 1MB buffer
            sha.update(chunk)
            f.write(chunk)

    file_hash = sha.hexdigest()

    return {
        "filename": file.filename,
        "saved_path": str(file_path),
        "sha256": file_hash,
        "sample_rate_hz": sample_rate,
        "center_freq_hz": center_freq,
        "message": "File ingested and cryptographically sealed with SHA-256.",
    }


@app.get("/api/analyze/{filename}")
def run_analysis(
    filename: str,
    sample_rate: float = 2000000.0,
    center_freq: float = 0.0,
):
    """
    Executes automated DSP parameter extraction and modulation recognition.
    """
    file_path = UPLOAD_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"File {filename} not found.")

    ext = file_path.suffix.lower()

    if ext == ".wav":
        result = analyze_wav_signal(str(file_path))
    else:
        # IQ binary file
        iq_samples, meta = IQParser.read_samples(str(file_path), max_samples=200000)
        result = analyze_iq_signal(
            iq_samples=iq_samples,
            sample_rate=sample_rate,
            center_freq_hz=center_freq,
        )
        result["file_metadata"] = meta

    result["file_sha256"] = IQParser.compute_sha256(str(file_path))
    result["filename"] = filename

    return JSONResponse(result)


@app.get("/api/report/{filename}/pdf")
def get_pdf_report(filename: str, sample_rate: float = 2000000.0, center_freq: float = 0.0):
    """
    Generates and returns Section 65B court-admissible PDF report.
    """
    file_path = UPLOAD_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    ext = file_path.suffix.lower()
    if ext == ".wav":
        result = analyze_wav_signal(str(file_path))
    else:
        iq_samples, meta = IQParser.read_samples(str(file_path), max_samples=200000)
        result = analyze_iq_signal(iq_samples, sample_rate, center_freq)

    result["file_sha256"] = IQParser.compute_sha256(str(file_path))

    pdf_out = OUTPUT_DIR / f"{Path(filename).stem}_Report.pdf"
    generate_forensic_pdf(result, str(file_path), str(pdf_out))

    return FileResponse(
        str(pdf_out),
        media_type="application/pdf",
        filename=f"{Path(filename).stem}_Forensic_Report.pdf",
    )


@app.get("/api/report/{filename}/json")
def get_json_report(filename: str, sample_rate: float = 2000000.0, center_freq: float = 0.0):
    """
    Exports full structured analysis metrics as a downloadable JSON file.
    Satisfies the 'CSV/JSON Data Export' requirement from the problem statement.
    """
    file_path = UPLOAD_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    ext = file_path.suffix.lower()
    if ext == ".wav":
        result = analyze_wav_signal(str(file_path))
    else:
        iq_samples, meta = IQParser.read_samples(str(file_path), max_samples=200000)
        result = analyze_iq_signal(iq_samples, sample_rate, center_freq)
        result["file_metadata"] = meta

    result["file_sha256"] = IQParser.compute_sha256(str(file_path))
    result["filename"] = filename

    json_out = OUTPUT_DIR / f"{Path(filename).stem}_Analysis.json"
    export_analysis_json(result, str(json_out))

    return FileResponse(
        str(json_out),
        media_type="application/json",
        filename=f"{Path(filename).stem}_WaveScope_Analysis.json",
    )


@app.get("/api/report/{filename}/csv")
def get_csv_report(filename: str, sample_rate: float = 2000000.0, center_freq: float = 0.0):
    """
    Exports summary signal parameters as a structured CSV file.
    Satisfies the 'CSV/JSON Data Export' requirement from the problem statement.
    """
    import csv

    file_path = UPLOAD_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    ext = file_path.suffix.lower()
    if ext == ".wav":
        result = analyze_wav_signal(str(file_path))
    else:
        iq_samples, meta = IQParser.read_samples(str(file_path), max_samples=200000)
        result = analyze_iq_signal(iq_samples, sample_rate, center_freq)
        result["file_metadata"] = meta

    result["file_sha256"] = IQParser.compute_sha256(str(file_path))
    result["filename"] = filename

    csv_out = OUTPUT_DIR / f"{Path(filename).stem}_Parameters.csv"
    summary = result.get("summary", {})
    bw = result.get("bandwidth", {})
    cums = result.get("cumulants", {})
    demod = result.get("demodulation", {})
    fec = result.get("fec_identification", {})
    evm = result.get("evm", {})

    with open(csv_out, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Parameter", "Value", "Unit / Standard", "Notes"])
        writer.writerow(["Filename", filename, "N/A", "Input signal capture"])
        writer.writerow(["SHA-256", result.get("file_sha256", ""), "Cryptographic Hash", "Section 65B tamper evidence"])
        writer.writerow(["Modulation Candidate", summary.get("modulation_candidate", "UNKNOWN"), "Classification", f"Confidence: {summary.get('confidence', 0)*100:.1f}%"])
        writer.writerow(["Sample Rate", summary.get("sample_rate_hz", sample_rate), "Hz", "Baseband sampling rate"])
        writer.writerow(["Duration", summary.get("duration_s", 0), "Seconds", "Total analyzed duration"])
        writer.writerow(["Occupied Bandwidth (99%)", bw.get("obw_99_hz", summary.get("occupied_bandwidth_hz", 0)), "Hz", "ITU-R SM.328"])
        writer.writerow(["3-dB Bandwidth", bw.get("bw_3db_hz", 0), "Hz", "Half-power bandwidth"])
        writer.writerow(["Estimated SNR", summary.get("estimated_snr_db", 0), "dB", "Welch PSD min-stats"])
        writer.writerow(["Noise Floor", summary.get("noise_floor_dbm_hz", 0), "dBm/Hz", "Minimum statistics"])
        writer.writerow(["Carrier Frequency Offset (CFO)", summary.get("cfo_hz", 0), "Hz", "M-th power squaring"])
        writer.writerow(["EVM", evm.get("evm_pct", "N/A"), "%", "Constellation error vector magnitude"])
        writer.writerow(["Fourth-Order Cumulant κ42", cums.get("kappa42", "N/A"), "Dimensionless", "HOC modulation invariant"])
        writer.writerow(["Circularity |C20|/C21", cums.get("circularity", "N/A"), "Dimensionless", "Rotation symmetry invariant"])
        writer.writerow(["Demodulation Slicer", demod.get("method", "N/A"), "Algorithm", f"Bits sliced: {demod.get('bit_count', 0)}"])
        writer.writerow(["Estimated Baud Rate", demod.get("estimated_baud_hz", 0), "Baud", "Transition autocorrelation"])
        writer.writerow(["Channel Coding (FEC)", summary.get("coding_standard", fec.get("standard_name", "UNCODED")), "Standard", f"Identified FEC: {summary.get('channel_coding', fec.get('identified_fec', 'NONE'))}"])
        writer.writerow(["Syndrome Error Rate", fec.get("syndrome_error_rate", "N/A"), "Ratio", "Parity check syndrome test"])
        if summary.get("detected_dtmf") and summary.get("detected_dtmf") != "None":
            writer.writerow(["DTMF Dialed Digits", summary.get("detected_dtmf"), "ITU-T Q.23", "Goertzel dual-tone filter"])
        if summary.get("detected_ctcss_tone") and summary.get("detected_ctcss_tone") != "None":
            writer.writerow(["CTCSS Squelch Tone", summary.get("detected_ctcss_tone"), "Hz", "Subaudible squelch filter"])

    return FileResponse(
        str(csv_out),
        media_type="text/csv",
        filename=f"{Path(filename).stem}_WaveScope_Parameters.csv",
    )
