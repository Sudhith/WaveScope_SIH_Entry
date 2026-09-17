"""
WaveScope Blind Payload & Message Extraction Engine
Analyzes demodulated bitstreams to identify:
1. Human-readable ASCII / UTF-8 strings across all 8 bit-phase alignments
2. Known telemetry sync words & preambles (CCSDS, HDLC, Barker codes)
3. Shannon entropy to classify payload as Plaintext, Encrypted/Compressed, or Idle
4. Formatted Wireshark-style Hex + ASCII payload dump
"""

import numpy as np
from typing import Dict, Any, List, Optional


# Known Synchronization Patterns & Preambles (bit strings)
KNOWN_SYNC_PATTERNS = [
    {
        "name": "CCSDS Spacecraft ASM (0x1ACFFC1D)",
        "bits": "00011010110011111111110000011101",
        "standard": "CCSDS 131.0-B-3 / NASA / ESA Telemetry",
        "type": "Frame Synchronization",
    },
    {
        "name": "HDLC / AX.25 Flag (0x7E)",
        "bits": "01111110",
        "standard": "ISO 3309 / AX.25 Packet Radio / APRS",
        "type": "Frame Delimiter",
    },
    {
        "name": "Barker-11 Code",
        "bits": "11100010010",
        "standard": "IEEE 802.11 DSSS / Radar / Defense Telemetry",
        "type": "Preamble / Spreading",
    },
    {
        "name": "Barker-13 Code",
        "bits": "1111100110101",
        "standard": "Satellite Uplink / Tactical DSSS",
        "type": "Preamble / Spreading",
    },
    {
        "name": "Alternating Clock Preamble (0xAA)",
        "bits": "1010101010101010",
        "standard": "Universal FSK / PSK Bit Synchronization",
        "type": "Clock Acquisition",
    },
    {
        "name": "Alternating Clock Preamble (0x55)",
        "bits": "0101010101010101",
        "standard": "Universal Inverted Bit Synchronization",
        "type": "Clock Acquisition",
    },
]


def compute_shannon_entropy(byte_array: np.ndarray) -> float:
    """Computes Shannon entropy in bits per byte (0.0 to 8.0)."""
    if len(byte_array) == 0:
        return 0.0
    _, counts = np.unique(byte_array, return_counts=True)
    probabilities = counts / len(byte_array)
    entropy = -np.sum(probabilities * np.log2(probabilities + 1e-12))
    return float(round(entropy, 2))


def extract_ascii_strings(byte_array: np.ndarray, min_len: int = 4) -> List[str]:
    """Finds contiguous printable ASCII character sequences."""
    extracted = []
    current = []
    for b in byte_array:
        if 32 <= b <= 126:
            current.append(chr(b))
        else:
            if len(current) >= min_len:
                extracted.append("".join(current))
            current = []
    if len(current) >= min_len:
        extracted.append("".join(current))
    return extracted


def generate_hexdump(byte_array: np.ndarray, max_bytes: int = 64) -> str:
    """Formats bytes into a clean offset: hex ... ascii dump."""
    sub = byte_array[:max_bytes]
    lines = []
    for offset in range(0, len(sub), 16):
        chunk = sub[offset:offset + 16]
        hex_str = " ".join(f"{b:02X}" for b in chunk)
        ascii_str = "".join(chr(b) if 32 <= b <= 126 else "." for b in chunk)
        lines.append(f"{offset:04X}:  {hex_str:<48}  |{ascii_str}|")
    return "\n".join(lines)


def scan_sync_patterns(bit_str: str) -> List[Dict[str, Any]]:
    """Scans bit sequence for known frame synchronization markers."""
    detected = []
    for pat in KNOWN_SYNC_PATTERNS:
        target = pat["bits"]
        pos = bit_str.find(target)
        if pos != -1:
            detected.append({
                "name": pat["name"],
                "standard": pat["standard"],
                "type": pat["type"],
                "bit_offset": pos,
                "pattern_bits": target,
            })
    return detected


def destuff_hdlc(bit_array: np.ndarray) -> np.ndarray:
    """Removes stuffed zeros after five consecutive ones in HDLC frame data."""
    destuffed = []
    ones = 0
    for b in bit_array:
        if ones == 5:
            if b == 0:
                ones = 0
                continue  # Drop stuffed 0
            elif b == 1:
                ones = 0
                destuffed.append(b)
                continue
        destuffed.append(b)
        if b == 1:
            ones += 1
        else:
            ones = 0
    return np.array(destuffed, dtype=np.uint8)


def analyze_payload(hard_bits: Optional[np.ndarray]) -> Dict[str, Any]:
    """
    Master payload analysis on demodulated bits.
    Works blindly without requiring prior knowledge of packet framing.
    """
    if hard_bits is None or len(hard_bits) < 8:
        return {
            "has_payload": False,
            "detected_message": "No digital payload sliced (Analog audio or unmodulated noise)",
            "extracted_strings": [],
            "sync_words": [],
            "shannon_entropy": 0.0,
            "entropy_assessment": "NO_BITS",
            "hexdump": "No bits available",
            "bit_count": 0,
            "ones_ratio": 0.0,
        }

    n_bits = len(hard_bits)
    ones_count = int(np.sum(hard_bits == 1))
    ones_ratio = round(float(ones_count / n_bits), 3)

    sample_bits = hard_bits[:min(4000, n_bits)]
    bit_str = "".join(str(int(b)) for b in sample_bits)

    sync_words = scan_sync_patterns(bit_str)

    best_strings = []
    best_shift = 0
    best_order = "big"
    best_inv = False

    # 1. Blind sweep across polarities, endianness (MSB/LSB first), and bit shifts
    for inv in [False, True]:
        test_bits = (1 - hard_bits) if inv else hard_bits
        for order in ["big", "little"]:
            for shift in range(8):
                shifted_bits = test_bits[shift:]
                n_bytes = len(shifted_bits) // 8
                if n_bytes == 0:
                    continue
                byte_arr = np.packbits(shifted_bits[:n_bytes * 8], bitorder=order)
                found = extract_ascii_strings(byte_arr, min_len=4)
                total_len = sum(len(s) for s in found)
                best_len = sum(len(s) for s in best_strings)
                if total_len > best_len:
                    best_strings = found
                    best_shift = shift
                    best_order = order
                    best_inv = inv

    # 2. Check for HDLC destuffed packet text if HDLC flag (0x7E) was found
    if sync_words and any("HDLC" in sw["name"] for sw in sync_words):
        hdlc_match = next(sw for sw in sync_words if "HDLC" in sw["name"])
        after_flag = hard_bits[hdlc_match["bit_offset"] + 8:]
        if len(after_flag) >= 16:
            destuffed_bits = destuff_hdlc(after_flag)
            for order in ["big", "little"]:
                for shift in range(8):
                    sub = destuffed_bits[shift:]
                    n_b = len(sub) // 8
                    if n_b >= 4:
                        b_arr = np.packbits(sub[:n_b * 8], bitorder=order)
                        found = extract_ascii_strings(b_arr, min_len=4)
                        if sum(len(s) for s in found) > sum(len(s) for s in best_strings):
                            best_strings = found
                            best_shift = shift
                            best_order = order
                            best_inv = False

    active_bits = (1 - hard_bits) if best_inv else hard_bits
    base_bytes = np.packbits(hard_bits[: (n_bits // 8) * 8])
    aligned_bytes = (
        np.packbits(active_bits[best_shift : ((n_bits - best_shift) // 8) * 8], bitorder=best_order)
        if (best_shift != 0 or best_inv or best_order != "big")
        else base_bytes
    )

    entropy = compute_shannon_entropy(base_bytes)
    if entropy > 7.4:
        entropy_assessment = "HIGH_ENTROPY (Encrypted Payload / AES / Compressed Stream)"
    elif entropy >= 3.5:
        entropy_assessment = "STRUCTURED (Framed Telemetry or ASCII Plaintext)"
    else:
        entropy_assessment = "LOW_ENTROPY (Idle Beacon / Repeating Synchronization Sequence)"

    if best_strings:
        primary_msg = " | ".join(best_strings[:3])
        if len(best_strings) > 3:
            primary_msg += f" (+{len(best_strings) - 3} more strings)"
    elif sync_words:
        primary_msg = f"Framed Telemetry: {sync_words[0]['name']} at bit offset {sync_words[0]['bit_offset']}"
    elif entropy > 7.4:
        primary_msg = "Encrypted / Scrambled High-Entropy Bitstream"
    else:
        primary_msg = "Unstructured binary data (No printable ASCII or standard sync markers)"

    hexdump_text = generate_hexdump(aligned_bytes, max_bytes=64)

    return {
        "has_payload": True,
        "detected_message": primary_msg,
        "best_bit_alignment_shift": best_shift,
        "extracted_strings": best_strings,
        "sync_words": sync_words,
        "shannon_entropy": entropy,
        "entropy_assessment": entropy_assessment,
        "hexdump": hexdump_text,
        "bit_count": n_bits,
        "ones_ratio": ones_ratio,
    }
