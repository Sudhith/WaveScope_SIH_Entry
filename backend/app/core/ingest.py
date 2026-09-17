"""
WaveScope capture-parameter resolution — single owner.

Sample-rate, center-frequency and I/Q-format inference used to be implemented
twice: once in ``resolve_and_analyze()`` and once in ``POST /api/upload``. Both
callers independently re-derived the same policy, so the two entry points could
disagree about the parameters applied to one file (the upload response reported
a different effective sample rate than the analysis then used). This module is
the single owner of that policy; both callers delegate here.

Precedence (applied identically everywhere):

    sample rate  : explicit request > SDR header > filename metadata > 2 MSPS
    center freq  : explicit request > filename metadata > 0 Hz (baseband)
    I/Q format   : explicit request > auto-detection from the byte stream

WAV captures are a separate branch: their authoritative sample rate lives in the
RIFF header, and a corrupt header is a hard ingestion error.
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Optional

from .parsers.iq_parser import IQParser
from .parsers.wav_parser import WAVParser

#: Fallback for SDR captures recorded without a usable header or filename hint.
DEFAULT_SAMPLE_RATE_HZ = 2_000_000.0


@dataclass(frozen=True)
class CaptureParameters:
    """The resolved physical parameters applied to one capture."""

    is_wav: bool
    iq_format: str
    sample_rate_hz: float
    center_freq_hz: float
    sample_rate_source: str
    filename_metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def label(self) -> str:
        return "WAV" if self.is_wav else self.iq_format


def resolve_capture_parameters(
    filename: str,
    file_path: Path,
    sample_rate: Optional[float] = None,
    center_freq: Optional[float] = None,
    iq_format: Optional[str] = "auto",
    native_sample_rate_hz: Optional[float] = None,
) -> CaptureParameters:
    """
    Resolves the effective sample rate, center frequency and I/Q format.

    Args:
        filename: Original filename (may encode sample rate / center frequency).
        file_path: Resolved path on disk.
        sample_rate: Operator override in Hz.
        center_freq: Operator override in Hz.
        iq_format: Explicit I/Q layout, or "auto" for byte-stream detection.
        native_sample_rate_hz: Sample rate declared in the capture's own SDR
            header, if one has already been read. Higher precedence than the
            filename hint because it travels with the data.

    Raises:
        ValueError: A WAV header is unreadable, or an explicit I/Q format is
            not one this engine can parse.
    """
    ext = Path(filename).suffix.lower()
    is_wav = ext in (".wav", ".wave")
    fn_meta = IQParser.infer_filename_metadata(filename) or {}

    # Center frequency: operator override, then filename hint, else baseband.
    effective_fc = center_freq if (center_freq is not None and center_freq > 0) else fn_meta.get("center_freq_hz")
    if effective_fc is None or effective_fc <= 0:
        effective_fc = 0.0

    if is_wav:
        header = WAVParser.parse_header(str(file_path))
        return CaptureParameters(
            is_wav=True,
            iq_format="WAV",
            sample_rate_hz=float(header["sample_rate"]),
            center_freq_hz=float(effective_fc),
            sample_rate_source="WAV RIFF header",
            filename_metadata=fn_meta,
        )

    # I/Q layout
    requested = (iq_format or "auto").strip()
    if requested.lower() == "auto":
        resolved_format = IQParser.infer_format(str(file_path))
        fmt_source = "byte-stream auto-detection"
    else:
        if requested not in IQParser.FORMAT_SPECS:
            raise ValueError(
                f"Unsupported IQ format '{requested}'. Valid choices: "
                f"{list(IQParser.FORMAT_SPECS.keys())} or 'auto'."
            )
        resolved_format = requested
        fmt_source = "operator override"

    # Sample rate
    if sample_rate is not None and sample_rate > 0:
        effective_sr, sr_source = float(sample_rate), "operator override"
    elif native_sample_rate_hz:
        effective_sr, sr_source = float(native_sample_rate_hz), "SDR capture header"
    elif fn_meta.get("sample_rate_hz"):
        effective_sr, sr_source = float(fn_meta["sample_rate_hz"]), "filename metadata"
    else:
        effective_sr, sr_source = DEFAULT_SAMPLE_RATE_HZ, "engine default (2 MSPS)"

    return CaptureParameters(
        is_wav=False,
        iq_format=resolved_format,
        sample_rate_hz=effective_sr,
        center_freq_hz=float(effective_fc),
        sample_rate_source=f"{sr_source}; format from {fmt_source}",
        filename_metadata=fn_meta,
    )
