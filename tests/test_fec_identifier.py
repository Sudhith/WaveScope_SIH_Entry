import sys
from pathlib import Path
import numpy as np
import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from app.core.dsp.fec_identifier import (
    gf2_rank, encode_nasa_k7, encode_gsm_k5, identify_channel_code
)
from app.core.dsp.iq_analyzer import analyze_iq_signal


def test_gf2_rank_properties():
    # Identity matrix has full rank
    eye = np.eye(10, dtype=np.uint8)
    assert gf2_rank(eye) == 10

    # Matrix with identical rows has rank 1
    ones = np.ones((5, 5), dtype=np.uint8)
    assert gf2_rank(ones) == 1

    # Zero matrix has rank 0
    zeros = np.zeros((6, 6), dtype=np.uint8)
    assert gf2_rank(zeros) == 0


def test_nasa_k7_encoder_and_identifier():
    np.random.seed(101)
    bits = np.random.randint(0, 2, 600, dtype=np.uint8)
    encoded = encode_nasa_k7(bits)
    assert len(encoded) == 2 * len(bits)

    result = identify_channel_code(encoded)
    assert result["identified_fec"] == "CONV_RATE_1/2_NASA_K7"
    assert result["is_standard_code"] is True
    assert result["confidence"] > 0.95
    assert result["constraint_length"] == 7
    assert result["code_rate"] == "1/2"


def test_gsm_k5_encoder_and_identifier():
    np.random.seed(202)
    bits = np.random.randint(0, 2, 600, dtype=np.uint8)
    encoded = encode_gsm_k5(bits)
    assert len(encoded) == 2 * len(bits)

    result = identify_channel_code(encoded)
    assert result["identified_fec"] == "CONV_RATE_1/2_GSM_K5"
    assert result["is_standard_code"] is True
    assert result["confidence"] > 0.95
    assert result["constraint_length"] == 5


def test_uncoded_stream_rejection():
    np.random.seed(303)
    rand_bits = np.random.randint(0, 2, 800, dtype=np.uint8)
    result = identify_channel_code(rand_bits)
    assert result["is_standard_code"] is False
    assert result["identified_fec"] == "UNCODED_OR_UNKNOWN_FEC"


def test_analog_none_handling():
    result = identify_channel_code(None)
    assert result["identified_fec"] == "NONE_OR_ANALOG"
    assert result["is_standard_code"] is False


def test_end_to_end_iq_to_fec():
    """
    End-to-End Proof of Chain:
    1. Message bits -> NASA K=7 Convolutional Encoder (171/133)
    2. BPSK Baseband Modulation (upsampled to sps=8, SNR=20dB)
    3. IQ Analyzer executes Welch PSD, CFO, Demodulation (Bit Slicing)
    4. FEC Identifier blindly recognizes NASA Voyager Standard from demodulated bits!
    """
    np.random.seed(42)
    msg_bits = np.random.randint(0, 2, 500, dtype=np.uint8)
    fec_bits = encode_nasa_k7(msg_bits)

    # BPSK modulate
    sps = 8
    fs = 2000000.0
    symbols = (2 * fec_bits.astype(np.float32) - 1.0).astype(np.complex64)
    iq = np.repeat(symbols, sps)

    # Add light noise (SNR 20 dB)
    pwr = np.mean(np.abs(iq) ** 2)
    noise = ((np.random.randn(len(iq)) + 1j * np.random.randn(len(iq)))
             * np.sqrt(pwr / 100.0 / 2)).astype(np.complex64)
    noisy_iq = (iq + noise).astype(np.complex64)

    analysis = analyze_iq_signal(noisy_iq, sample_rate=fs)

    assert analysis["summary"]["modulation_candidate"] == "BPSK"
    assert analysis["summary"]["channel_coding"] == "CONV_RATE_1/2_NASA_K7"
    assert analysis["summary"]["coding_confidence"] > 0.90
