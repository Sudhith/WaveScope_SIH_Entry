import sys
from pathlib import Path
import numpy as np
import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from app.core.dsp.demodulator import demodulate, estimate_samples_per_symbol

FS = 2000000.0
SPS = 8
BAUD = FS / SPS

def _make_bpsk(num_symbols=1000, sps=SPS, snr_db=15.0, seed=42):
    np.random.seed(seed)
    bits = np.random.randint(0, 2, num_symbols)
    symbols = (2 * bits - 1).astype(np.complex64)
    signal = np.repeat(symbols, sps)
    pwr = np.mean(np.abs(signal) ** 2)
    noise = ((np.random.randn(len(signal)) + 1j * np.random.randn(len(signal)))
             * np.sqrt(pwr / (10**(snr_db/10)) / 2)).astype(np.complex64)
    return (signal + noise).astype(np.complex64), bits

def _make_qpsk(num_symbols=1000, sps=SPS, snr_db=15.0, seed=7):
    np.random.seed(seed)
    i_bits = np.random.randint(0, 2, num_symbols)
    q_bits = np.random.randint(0, 2, num_symbols)
    syms = ((2*i_bits-1) + 1j*(2*q_bits-1)) / np.sqrt(2)
    signal = np.repeat(syms, sps).astype(np.complex64)
    pwr = np.mean(np.abs(signal) ** 2)
    noise = ((np.random.randn(len(signal)) + 1j * np.random.randn(len(signal)))
             * np.sqrt(pwr / (10**(snr_db/10)) / 2)).astype(np.complex64)
    return (signal + noise).astype(np.complex64), i_bits, q_bits

def test_bpsk_demodulation_ber():
    sig, true_bits = _make_bpsk(snr_db=15.0)
    result = demodulate(sig, 'BPSK', FS, baud_rate_hint=BAUD)
    assert result['method'] == 'BPSK'
    assert result['hard_bits'] is not None
    assert result['soft_llrs'] is not None
    bits = result['hard_bits']
    n = min(len(true_bits), len(bits))
    ber = min(np.mean(true_bits[:n] != bits[:n]), np.mean(true_bits[:n] != (1-bits[:n])))
    assert ber < 0.05

def test_qpsk_demodulation_even_bits():
    sig_q, i_b, q_b = _make_qpsk(snr_db=15.0)
    res_q = demodulate(sig_q, 'QPSK', FS, baud_rate_hint=BAUD)
    assert res_q['method'] == 'QPSK'
    assert res_q['bit_count'] % 2 == 0
    assert res_q['bit_count'] > 0

def test_fm_audio_fallback():
    t = np.arange(16384) / FS
    fm_sig = np.exp(1j * 2*np.pi * 25000 * np.cumsum(np.sin(2*np.pi*1000*t)) / FS).astype(np.complex64)
    res_fm = demodulate(fm_sig, 'FM', FS)
    assert res_fm['method'] == 'FM_AUDIO'
    assert res_fm['hard_bits'] is None

def test_unsupported_modulation():
    noise = (np.random.randn(4096) + 1j*np.random.randn(4096)).astype(np.complex64)
    res = demodulate(noise, 'UNKNOWN_MODE', FS)
    assert res['method'] == 'UNSUPPORTED'
    assert res['hard_bits'] is None
