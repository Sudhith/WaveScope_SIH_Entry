"""
WaveScope Evidence Integrity Module
Single owner of the Section 65B tamper-evidence check shared by the PDF and
TXT report generators: re-hash the evidence file on disk and compare with the
hash recorded at ingestion time.
"""

import os
import hashlib
from typing import Optional, Tuple


def verify_evidence_integrity(
    analysis_result: dict, input_file_path: str
) -> Tuple[Optional[str], Optional[str], bool]:
    """
    Returns (ingestion_sha256, current_disk_sha256, is_intact).

    `ingestion_sha256` comes from the analysis record (captured at upload);
    if absent it falls back to the current disk hash. `is_intact` is False
    whenever the two hashes exist and disagree — chain-of-custody violation.
    """
    ingestion_sha256 = analysis_result.get("file_sha256")
    current_disk_sha256 = None
    if os.path.exists(input_file_path):
        sha = hashlib.sha256()
        with open(input_file_path, "rb") as f:
            while chunk := f.read(1048576):
                sha.update(chunk)
        current_disk_sha256 = sha.hexdigest()

    if not ingestion_sha256:
        ingestion_sha256 = current_disk_sha256

    is_intact = (
        ingestion_sha256 is not None
        and current_disk_sha256 is not None
        and ingestion_sha256 == current_disk_sha256
    )
    return ingestion_sha256, current_disk_sha256, is_intact
