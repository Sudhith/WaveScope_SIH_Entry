import os
import sys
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
from app.core.ingest import resolve_capture_parameters
from app.core.dsp.iq_analyzer import analyze_iq_signal
from app.core.dsp.wav_analyzer import analyze_wav_signal
from app.reports.forensic_pdf import generate_forensic_pdf
from app.reports.forensic_txt import generate_forensic_txt
from app.reports.json_export import export_analysis_json
from app.reports.csv_export import export_parameters_csv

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


def safe_upload_name(filename: str) -> str:
    """
    Sanitizes a client-supplied filename for safe storage under UPLOAD_DIR.

    Strips any directory component (prevents '../' path traversal), replaces
    path-hostile characters, and enforces a non-empty basename. Call this
    BEFORE any filesystem write or read that uses client input.
    """
    name = os.path.basename(filename.replace("\\", "/"))
    name = name.replace("..", "_")
    name = "".join(c if (c.isalnum() or c in " ._-") else "_" for c in name).strip(". ")
    return name or "unnamed_capture.iq"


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
    file_path = (UPLOAD_DIR / safe_upload_name(filename)).resolve()
    if UPLOAD_DIR.resolve() not in file_path.parents:
        raise HTTPException(status_code=400, detail="Invalid file path.")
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

    # Single owner of ingestion policy - see app/core/ingest.py. Both this
    # analyzer and POST /api/upload delegate here so the parameters reported at
    # upload time are exactly the parameters the DSP chain then applies.
    try:
        params = resolve_capture_parameters(
            filename, file_path, sample_rate, center_freq, iq_format
        )
    except ValueError as ve:
        detail = str(ve)
        if "WAV" in detail or "RIFF" in detail:
            raise HTTPException(status_code=400, detail=f"Invalid or corrupt WAV file: {detail}")
        raise HTTPException(status_code=400, detail=detail)

    if params.is_wav:
        try:
            result = analyze_wav_signal(str(file_path), center_freq_hz=params.center_freq_hz)
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=f"Invalid or corrupt WAV file: {str(ve)}")
        except Exception as e:
            raise HTTPException(status_code=422, detail=f"WAV signal analysis error: {str(e)}")
    else:
        try:
            iq_samples, meta = IQParser.read_samples(
                str(file_path), dtype=params.iq_format, max_samples=200000
            )
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Failed to read IQ samples: {str(e)}")

        if len(iq_samples) < 16:
            raise HTTPException(
                status_code=400,
                detail=f"File '{filename}' contains insufficient samples for DSP analysis (minimum 16 samples required)."
            )

        # Re-resolve once the capture's own header rate is known: an SDR header
        # outranks a filename hint. Precedence still lives solely in ingest.py.
        if meta.get("native_sample_rate_hz"):
            params = resolve_capture_parameters(
                filename,
                file_path,
                sample_rate,
                center_freq,
                iq_format,
                native_sample_rate_hz=meta.get("native_sample_rate_hz"),
            )

        try:
            result = analyze_iq_signal(
                iq_samples=iq_samples,
                sample_rate=params.sample_rate_hz,
                center_freq_hz=params.center_freq_hz,
                total_captured_samples=meta.get("total_samples"),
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

    safe_name = safe_upload_name(file.filename)
    file_path = UPLOAD_DIR / safe_name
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

    # Single owner of ingestion policy - see app/core/ingest.py. This is the
    # same resolver the analyzer uses, so what upload reports here is exactly
    # what the DSP chain will apply to this file.
    try:
        params = resolve_capture_parameters(safe_name, file_path, sample_rate, center_freq)
    except Exception as e:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail=f"Could not resolve capture parameters: {str(e)}"
        )

    return {
        "filename": safe_name,
        "saved_path": str(file_path),
        "sha256": sha.hexdigest(),
        "file_size_bytes": total_bytes,
        "detected_format": params.label,
        "sample_rate_hz": params.sample_rate_hz,
        "sample_rate_source": params.sample_rate_source,
        "center_freq_hz": params.center_freq_hz,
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


# Report formats share one route: identical validation, analysis and error
# handling, differing only in the renderer, output filename and media type.
# They used to be four near-identical handlers, so any fix to the report flow
# had to be made four times (and once was not).
REPORT_FORMATS = {
    "pdf": {
        "media_type": "application/pdf",
        "suffix": "_Report.pdf",
        "download": "_Forensic_Report.pdf",
        "render": lambda result, src, out: generate_forensic_pdf(result, src, out),
    },
    "txt": {
        "media_type": "text/plain; charset=utf-8",
        "suffix": "_Docket.txt",
        "download": "_Docket.txt",
        "render": lambda result, src, out: generate_forensic_txt(result, src, out),
    },
    "json": {
        "media_type": "application/json",
        "suffix": "_Analysis.json",
        "download": "_WaveScope_Analysis.json",
        "render": lambda result, src, out: export_analysis_json(result, out),
    },
    "csv": {
        "media_type": "text/csv",
        "suffix": "_Parameters.csv",
        "download": "_WaveScope_Parameters.csv",
        "render": lambda result, src, out: export_parameters_csv(result, result["filename"], out),
    },
}


@app.get("/api/report/{filename}/{fmt}")
def get_forensic_report(
    filename: str,
    fmt: str,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
):
    """
    Generates and returns a forensic deliverable for one capture.

    Supported formats:
      * pdf  - Section 65B court-admissible report
      * txt  - human-readable plain text docket
      * json - full structured analysis metrics
      * csv  - the exported signal parameter table
    """
    spec = REPORT_FORMATS.get(fmt.lower())
    if spec is None:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported report format '{fmt}'. Valid formats: {list(REPORT_FORMATS.keys())}.",
        )

    result = resolve_and_analyze(filename, sample_rate, center_freq, iq_format)
    stem = Path(result["filename"]).stem
    source_path = UPLOAD_DIR / result["filename"]
    out_path = OUTPUT_DIR / f"{stem}{spec['suffix']}"
    spec["render"](result, str(source_path), str(out_path))

    return FileResponse(
        str(out_path),
        media_type=spec["media_type"],
        filename=f"{stem}{spec['download']}",
    )
