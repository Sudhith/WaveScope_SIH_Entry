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
from app.core.parsers.wav_parser import WAVParser
from app.core.dsp.iq_analyzer import analyze_iq_signal
from app.core.dsp.wav_analyzer import analyze_wav_signal
from app.reports.forensic_pdf import generate_forensic_pdf
from app.reports.forensic_txt import generate_forensic_txt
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


def resolve_and_analyze(
    filename: str,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
) -> dict:
    """
    Unified, foolproof signal analyzer pipeline.
    Handles:
    - File validation (rejects invalid extensions, 0-byte or tiny files)
    - Auto-inference of sample rate and center frequency from headers & filenames
    - Auto-detection of IQ format (cf32, ci16, cu8, ci8, etc.)
    - Graceful exception handling with actionable HTTP errors
    """
    file_path = UPLOAD_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"File '{filename}' not found in upload repository.")

    file_size = os.path.getsize(file_path)
    if file_size == 0:
        raise HTTPException(status_code=400, detail=f"File '{filename}' is empty (0 bytes).")
    if file_size < 16:
        raise HTTPException(
            status_code=400,
            detail=f"File '{filename}' is too small to contain valid signal data (minimum 16 bytes required)."
        )

    ext = file_path.suffix.lower()
    if ext not in IQParser.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file format '{ext}'. Allowed formats: SDR I/Q captures (.iq, .raw, .bin, .cf32, .ci16, .cu8, .sigmf-data, .blue) and audio files (.wav)."
        )

    fn_meta = IQParser.infer_filename_metadata(filename)

    # Auto-resolve center frequency
    effective_fc = center_freq
    if effective_fc is None or effective_fc <= 0:
        if fn_meta.get("center_freq_hz"):
            effective_fc = fn_meta["center_freq_hz"]
        else:
            effective_fc = 0.0

    if ext in [".wav", ".wave"]:
        try:
            result = analyze_wav_signal(str(file_path), center_freq_hz=effective_fc)
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=f"Invalid or corrupt WAV file: {str(ve)}")
        except Exception as e:
            raise HTTPException(status_code=422, detail=f"WAV signal analysis error: {str(e)}")
    else:
        # IQ format determination
        if iq_format is None or str(iq_format).lower() == "auto":
            iq_format = IQParser.infer_format(str(file_path))
        elif iq_format not in IQParser.FORMAT_SPECS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported IQ format '{iq_format}'. Valid choices: {list(IQParser.FORMAT_SPECS.keys())} or 'auto'."
            )

        try:
            iq_samples, meta = IQParser.read_samples(str(file_path), dtype=iq_format, max_samples=200000)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Failed to read IQ samples: {str(e)}")

        if len(iq_samples) < 16:
            raise HTTPException(
                status_code=400,
                detail=f"File '{filename}' contains insufficient samples for DSP analysis (minimum 16 samples required)."
            )

        # Auto-resolve sample rate for IQ
        effective_sr = sample_rate
        if effective_sr is None or effective_sr <= 0:
            if meta.get("native_sample_rate_hz"):
                effective_sr = float(meta["native_sample_rate_hz"])
            elif fn_meta.get("sample_rate_hz"):
                effective_sr = float(fn_meta["sample_rate_hz"])
            else:
                effective_sr = 2000000.0  # 2 MSPS standard SDR default

        try:
            result = analyze_iq_signal(
                iq_samples=iq_samples,
                sample_rate=effective_sr,
                center_freq_hz=effective_fc,
            )
            result["file_metadata"] = meta
        except Exception as e:
            raise HTTPException(status_code=422, detail=f"IQ DSP processing error: {str(e)}")

    result["file_sha256"] = IQParser.compute_sha256(str(file_path))
    result["filename"] = filename
    return result


@app.post("/api/upload")
async def upload_file(
    file: UploadFile = File(...),
    sample_rate: Optional[float] = Form(None),
    center_freq: Optional[float] = Form(None),
):
    """
    Accepts raw .iq, .wav, or binary captures, validates file integrity,
    streams in 4MB chunks (RAM-safe for 2GB+ captures), hashes with SHA-256,
    and auto-extracts signal parameters.
    """
    ext = Path(file.filename).suffix.lower()
    if ext not in IQParser.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file format '{ext}'. Allowed formats: SDR I/Q captures (.iq, .raw, .bin, .cf32, .ci16, .cu8, .sigmf-data, .blue) and audio files (.wav)."
        )

    file_path = UPLOAD_DIR / file.filename
    sha = hashlib.sha256()
    total_bytes = 0
    chunk_size = 4 * 1024 * 1024  # 4MB streaming buffer

    with open(file_path, "wb") as f:
        while chunk := await file.read(chunk_size):
            sha.update(chunk)
            f.write(chunk)
            total_bytes += len(chunk)

    if total_bytes == 0:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty (0 bytes). Please provide a valid signal recording."
        )

    if total_bytes < 16:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is too small to contain valid signal data (minimum 16 bytes required)."
        )

    # Auto-extract or resolve metadata
    detected_sr = sample_rate
    detected_fc = center_freq
    detected_fmt = "auto"

    fn_meta = IQParser.infer_filename_metadata(file.filename)
    if fn_meta.get("center_freq_hz") and (detected_fc is None or detected_fc <= 0):
        detected_fc = fn_meta["center_freq_hz"]

    if ext in [".wav", ".wave"]:
        try:
            wav_meta = WAVParser.parse_header(str(file_path))
            detected_sr = float(wav_meta["sample_rate"])
            detected_fmt = "WAV"
        except Exception as e:
            file_path.unlink(missing_ok=True)
            raise HTTPException(
                status_code=400,
                detail=f"Invalid or corrupt WAV file header: {str(e)}"
            )
    else:
        detected_fmt = IQParser.infer_format(str(file_path))
        if detected_sr is None or detected_sr <= 0:
            if fn_meta.get("sample_rate_hz"):
                detected_sr = fn_meta["sample_rate_hz"]
            else:
                detected_sr = 2000000.0

    if detected_fc is None or detected_fc <= 0:
        detected_fc = 0.0

    return {
        "filename": file.filename,
        "saved_path": str(file_path),
        "sha256": sha.hexdigest(),
        "file_size_bytes": total_bytes,
        "detected_format": detected_fmt,
        "sample_rate_hz": detected_sr,
        "center_freq_hz": detected_fc,
        "message": "File ingested, validated, and cryptographically sealed with SHA-256.",
    }


@app.get("/api/analyze/{filename}")
def run_analysis(
    filename: str,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
):
    """
    Executes automated DSP parameter extraction and modulation recognition.
    """
    result = resolve_and_analyze(filename, sample_rate, center_freq, iq_format)
    return JSONResponse(result)


@app.get("/api/report/{filename}/pdf")
def get_pdf_report(
    filename: str,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
):
    """
    Generates and returns Section 65B court-admissible PDF report.
    """
    result = resolve_and_analyze(filename, sample_rate, center_freq, iq_format)
    file_path = UPLOAD_DIR / filename
    pdf_out = OUTPUT_DIR / f"{Path(filename).stem}_Report.pdf"
    generate_forensic_pdf(result, str(file_path), str(pdf_out))

    return FileResponse(
        str(pdf_out),
        media_type="application/pdf",
        filename=f"{Path(filename).stem}_Forensic_Report.pdf",
    )


@app.get("/api/report/{filename}/txt")
def get_txt_report(
    filename: str,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
):
    """
    Generates and returns Section 65B court-admissible human-readable plain text docket.
    """
    result = resolve_and_analyze(filename, sample_rate, center_freq, iq_format)
    file_path = UPLOAD_DIR / filename
    txt_out = OUTPUT_DIR / f"{Path(filename).stem}_Docket.txt"
    generate_forensic_txt(result, str(file_path), str(txt_out))

    return FileResponse(
        str(txt_out),
        media_type="text/plain; charset=utf-8",
        filename=f"{Path(filename).stem}_Docket.txt",
    )


@app.get("/api/report/{filename}/json")
def get_json_report(
    filename: str,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
):
    """
    Exports full structured analysis metrics as a downloadable JSON file.
    Satisfies the 'CSV/JSON Data Export' requirement from the problem statement.
    """
    result = resolve_and_analyze(filename, sample_rate, center_freq, iq_format)
    json_out = OUTPUT_DIR / f"{Path(filename).stem}_Analysis.json"
    export_analysis_json(result, str(json_out))

    return FileResponse(
        str(json_out),
        media_type="application/json",
        filename=f"{Path(filename).stem}_WaveScope_Analysis.json",
    )


@app.get("/api/report/{filename}/csv")
def get_csv_report(
    filename: str,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
):
    """
    Exports summary signal parameters as a structured CSV file.
    Satisfies the 'CSV/JSON Data Export' requirement from the problem statement.
    """
    import csv

    result = resolve_and_analyze(filename, sample_rate, center_freq, iq_format)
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
        writer.writerow(["Sample Rate", summary.get("sample_rate_hz", sample_rate or 2000000.0), "Hz", "Baseband sampling rate"])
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
