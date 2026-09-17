"""
WaveScope Payload & Message Extraction Unit Tests
Verifies ASCII text extraction, sync word scanning, and Shannon entropy classification.
"""
import sys
from pathlib import Path
import numpy as np

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))

from app.core.dsp.payload_analyzer import analyze_payload, scan_sync_patterns, compute_shannon_entropy


def test_ascii_message_extraction_with_bit_offset():
    """Verify that a plain ASCII message is extracted even with a 5-bit blind slicing phase offset."""
    secret_message = "SOS EMERGENCY SIGNAL INTERCEPTED"
    bits = []
    for char in secret_message:
        b = ord(char)
        for i in range(7, -1, -1):
            bits.append((b >> i) & 1)

    # Prepend 5 arbitrary offset bits to simulate blind slicing
    offset_bits = np.concatenate([np.array([1, 1, 0, 1, 0], dtype=np.uint8), np.array(bits, dtype=np.uint8)])

    res = analyze_payload(offset_bits)
    assert res["has_payload"] is True
    assert "SOS EMERGENCY SIGNAL INTERCEPTED" in res["detected_message"]
    assert res["best_bit_alignment_shift"] == 5
    assert res["shannon_entropy"] < 7.4


def test_ccsds_sync_word_detection():
    """Verify that CCSDS spacecraft ASM marker (0x1ACFFC1D) is detected with correct bit offset."""
    ccsds_asm = "00011010110011111111110000011101"
    # 64 bits of dummy header + ASM + 100 bits of payload
    dummy_header = "0" * 64
    stream = dummy_header + ccsds_asm + ("1010" * 50)
    bits = np.array([int(b) for b in stream], dtype=np.uint8)

    res = analyze_payload(bits)
    assert len(res["sync_words"]) > 0
    names = [sw["name"] for sw in res["sync_words"]]
    assert any("CCSDS" in n for n in names)
    ccsds_match = next(sw for sw in res["sync_words"] if "CCSDS" in sw["name"])
    assert ccsds_match["bit_offset"] == 64


def test_barker_code_detection():
    """Verify Barker-11 and Barker-13 radar/telemetry preamble detection."""
    barker_11 = "11100010010"
    stream = "0000" + barker_11 + "1111"
    matches = scan_sync_patterns(stream)
    assert any("Barker-11" in m["name"] for m in matches)


def test_high_entropy_encrypted_detection():
    """Verify that random / encrypted bits yield high Shannon entropy."""
    np.random.seed(42)
    # Uniform random bytes simulate AES-256 encrypted payload
    random_bits = np.random.randint(0, 2, 8000, dtype=np.uint8)
    res = analyze_payload(random_bits)
    assert res["shannon_entropy"] >= 7.5
    assert "HIGH_ENTROPY" in res["entropy_assessment"]
