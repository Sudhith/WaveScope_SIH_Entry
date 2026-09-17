"""
generate_real_iq_test_files.py
Generates 3 realistic off-air-style IQ captures and tests them via the live server API.
"""
import sys
import os
import time
import json
import numpy as np
import urllib.request
import urllib.parse

sys.path.insert(0, 'backend')
sys.stdout.reconfigure(encoding='utf-8')

SR = 2_400_000  # 2.4 MHz sample rate (RTL-SDR typical)
np.random.seed(1337)

# ─── FILE 1: Wide-FM Broadcast Style ─────────────────────────────────────────
print("Generating FM broadcast IQ file...")
n = 120_000
t = np.arange(n) / SR
audio = 0.5*np.sin(2*np.pi*1000*t) + 0.3*np.sin(2*np.pi*3000*t) + 0.05*np.random.randn(n)
fm_dev = 75_000
phase = 2*np.pi*fm_dev * np.cumsum(audio) / SR
iq_fm = np.exp(1j * phase).astype(np.complex64)
noise = (np.random.randn(n) + 1j*np.random.randn(n)).astype(np.float32) * 0.0316
iq_fm += (noise[0::1] + 1j*noise[0::1]).astype(np.complex64) * 0
# proper noise
nn = (np.random.randn(n) + 1j*np.random.randn(n)).astype(np.complex64) * 0.032
iq_fm = (iq_fm + nn).astype(np.complex64)
out1 = os.path.join('uploads', 'fm_broadcast_2p4MHz.iq')
iq_fm.tofile(out1)
print(f"  Saved: {out1} ({os.path.getsize(out1)} bytes, {n} samples)")

# ─── FILE 2: QPSK with 1500 Hz CFO (real intercept scenario) ─────────────────
print("Generating QPSK + 1500 Hz CFO IQ file...")
sps = 8
n_syms = 8000
bits = np.random.randint(0, 2, n_syms * 2)
# QPSK: Gray coded
i_sym = (2*bits[0::2] - 1).astype(np.float32) / np.sqrt(2)
q_sym = (2*bits[1::2] - 1).astype(np.float32) / np.sqrt(2)
symbols = (i_sym + 1j*q_sym).astype(np.complex64)
iq_base = np.repeat(symbols, sps)
t_q = np.arange(len(iq_base)) / SR
cfo_hz = 1500.0
carrier = np.exp(1j * 2*np.pi * cfo_hz * t_q).astype(np.complex64)
iq_qpsk = iq_base * carrier
noise_q = (np.random.randn(len(iq_qpsk)) + 1j*np.random.randn(len(iq_qpsk))).astype(np.complex64) * 0.089
iq_qpsk = (iq_qpsk + noise_q).astype(np.complex64)
out2 = os.path.join('uploads', 'qpsk_1500hz_cfo.iq')
iq_qpsk.tofile(out2)
print(f"  Saved: {out2} ({os.path.getsize(out2)} bytes, {len(iq_qpsk)} samples)")

# ─── FILE 3: Pure Gaussian Noise (no signal) ─────────────────────────────────
print("Generating noise-only IQ file (edge case)...")
noise_only = (np.random.randn(50000) + 1j*np.random.randn(50000)).astype(np.complex64) * 0.1
out3 = os.path.join('uploads', 'noise_only.iq')
noise_only.tofile(out3)
print(f"  Saved: {out3} ({os.path.getsize(out3)} bytes)")

print("\nAll IQ files generated.\n")

# ─── API TEST via live server ─────────────────────────────────────────────────
BASE = 'http://127.0.0.1:8000'

def api_get(path):
    url = BASE + path
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def api_upload_and_analyze(filepath, sr, fc):
    fname = os.path.basename(filepath)
    # Upload
    import http.client, mimetypes
    boundary = 'WaveScope_Boundary_12345'
    with open(filepath, 'rb') as f:
        file_data = f.read()
    body = (
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="file"; filename="{fname}"\r\n'
        f'Content-Type: application/octet-stream\r\n\r\n'
    ).encode() + file_data + (
        f'\r\n--{boundary}\r\n'
        f'Content-Disposition: form-data; name="sample_rate"\r\n\r\n{sr}\r\n'
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="center_freq"\r\n\r\n{fc}\r\n'
        f'--{boundary}--\r\n'
    ).encode()
    conn = http.client.HTTPConnection('127.0.0.1', 8000, timeout=30)
    conn.request('POST', '/api/upload', body=body,
                 headers={'Content-Type': f'multipart/form-data; boundary={boundary}'})
    resp = conn.getresponse()
    up_data = json.loads(resp.read())
    conn.close()
    
    if 'filename' not in up_data:
        raise ValueError(f"Upload failed: {up_data}")
    
    # Analyze
    result = api_get(f'/api/analyze/{urllib.parse.quote(fname)}?sample_rate={sr}&center_freq={fc}')
    return result

# ─── Test 1: Health check ─────────────────────────────────────────────────────
print("=" * 60)
print("API TEST 1: Health Check")
try:
    health = api_get('/api/health')
    print(f"  Status: {health.get('status')} | System: {health.get('system')}")
except Exception as e:
    print(f"  FAILED - server not running? Error: {e}")
    print("  Make sure to start: uvicorn backend.main:app --port 8000")
    sys.exit(1)

# ─── Test 2: Real WAV files via API ──────────────────────────────────────────
print("\nAPI TEST 2: Real WAV Files")
wav_tests = [
    ('uploads/sine.wav',     48000, 0,         'Clean 1 kHz sine (expect AUDIO/VOICE, no DTMF)'),
    ('uploads/voice.wav',    48000, 0,         'Human voice (expect AUDIO/VOICE, no DTMF)'),
    ('uploads/car-horn.wav', 48000, 0,         'Car horn audio (expect AUDIO/VOICE, no DTMF)'),
]
for fpath, sr, fc, desc in wav_tests:
    if not os.path.exists(fpath):
        print(f"  SKIP (file missing): {fpath}")
        continue
    try:
        r = api_upload_and_analyze(fpath, sr, fc)
        s = r.get('summary', {})
        dtmf = s.get('detected_dtmf', 'None')
        mod = s.get('modulation_candidate', '?')
        snr = s.get('estimated_snr_db')
        obw = s.get('occupied_bandwidth_hz', 0)
        sha = r.get('file_sha256', '')[:16]
        status = 'PASS' if dtmf in ['None', '', None] else 'FAIL (false DTMF)'
        print(f"  [{status}] {os.path.basename(fpath)}")
        print(f"    Desc: {desc}")
        print(f"    Mod: {mod} | SNR: {snr:.1f} dB | OBW: {obw/1000:.2f} kHz | DTMF: {dtmf}")
        print(f"    SHA256: {sha}...")
        bw = r.get('bandwidth', {})
        print(f"    Duration: {s.get('duration_s')} s | 3dB BW: {bw.get('bw_3db_hz', 0)/1000:.2f} kHz")
    except Exception as e:
        import traceback
        print(f"  ERROR: {e}")
        traceback.print_exc()

# ─── Test 3: Synthetic Realistic IQ via API ───────────────────────────────────
print("\nAPI TEST 3: Realistic IQ Files")
iq_tests = [
    (out1, SR, 96_000_000,  'FM Broadcast (expect FM-like, kappa42~0)'),
    (out2, SR, 433_920_000, 'QPSK + 1500 Hz CFO (expect QPSK, CFO ~1500 Hz)'),
    (out3, SR, 433_920_000, 'Pure noise (expect unknown/noise-like)'),
]
for fpath, sr, fc, desc in iq_tests:
    if not os.path.exists(fpath):
        print(f"  SKIP: {fpath}")
        continue
    try:
        r = api_upload_and_analyze(fpath, sr, fc)
        s = r.get('summary', {})
        cums = r.get('cumulants', {})
        demod = r.get('demodulation', {})
        fec = r.get('fec_identification', {})
        sha = r.get('file_sha256', '')[:16]
        print(f"  [{os.path.basename(fpath)}]")
        print(f"    Desc: {desc}")
        print(f"    Modulation: {s.get('modulation_candidate')} ({s.get('confidence', 0)*100:.1f}%)")
        print(f"    CFO: {s.get('cfo_hz', 0):.1f} Hz | SNR: {s.get('estimated_snr_db', 0):.1f} dB")
        print(f"    OBW: {s.get('occupied_bandwidth_hz', 0)/1000:.2f} kHz")
        print(f"    kappa42: {cums.get('kappa42', 0):.4f} | circularity: {cums.get('circularity', 0):.4f}")
        print(f"    Demod: {demod.get('method')} | Bits: {demod.get('bit_count')} | Baud: {demod.get('estimated_baud_hz', 0)/1000:.1f} kHz")
        print(f"    FEC: {fec.get('identified_fec')} | Std: {fec.get('standard_name')}")
        print(f"    Bursts: {len(r.get('bursts', []))} | SHA256: {sha}...")
    except Exception as e:
        import traceback
        print(f"  ERROR: {e}")
        traceback.print_exc()

# ─── Test 4: PDF Report generation ───────────────────────────────────────────
print("\nAPI TEST 4: PDF Report Generation")
test_iq = 'qpsk_1500hz_cfo.iq'
try:
    url = f'{BASE}/api/report/{urllib.parse.quote(test_iq)}/pdf?sample_rate={SR}&center_freq=433920000'
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=30) as r:
        pdf_bytes = r.read()
        ct = r.headers.get('Content-Type', '')
    is_pdf = pdf_bytes[:4] == b'%PDF'
    print(f"  [{'PASS' if is_pdf else 'FAIL'}] PDF: {len(pdf_bytes)} bytes | Content-Type: {ct}")
    print(f"  PDF header: {pdf_bytes[:8]}")
except Exception as e:
    print(f"  ERROR: {e}")

# ─── Test 5: JSON Report generation ──────────────────────────────────────────
print("\nAPI TEST 5: JSON Report Download")
try:
    url = f'{BASE}/api/report/{urllib.parse.quote(test_iq)}/json?sample_rate={SR}&center_freq=433920000'
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=30) as r:
        json_bytes = r.read()
        ct = r.headers.get('Content-Type', '')
    data = json.loads(json_bytes)
    keys = list(data.keys())
    print(f"  [PASS] JSON: {len(json_bytes)} bytes | Keys: {keys}")
except Exception as e:
    print(f"  ERROR: {e}")

print("\n" + "=" * 60)
print("REAL FILE API TEST COMPLETE")
print("=" * 60)
