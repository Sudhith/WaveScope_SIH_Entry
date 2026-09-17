# 🤝 WaveScope Teammate Onboarding & Task Breakdown

Welcome to **WaveScope (SIH26147)**! This guide explains how our project is organized, how to run it locally on your computer, and how to divide tasks among team members.

---

## 👥 Task Allocation (Who Does What)

| Role | Teammate | Focus Area | Key Files to Work On |
|---|---|---|---|
| **Member 1 (Backend & API)** | Developer A | FastAPI server, endpoints, file handling | `backend/main.py`, `backend/app/reports/` |
| **Member 2 (DSP & Algorithms)** | Developer B | FFT, Welch PSD, OBW, Goertzel, Cumulants | `backend/app/core/dsp/` |
| **Member 3 (Datasets & ML)** | Developer C | Synthetic signals, RadioML loader, ONNX | `dataset_tools/`, `ml_training/` |
| **Member 4 (Frontend UI)** | Developer D | React dashboard, Plotly graphs, UI design | `frontend/src/` |
| **Member 5 (Forensics & Docs)** | Developer E | Section 65B PDF reports, pitch preparation | `docs/`, `backend/app/reports/forensic_pdf.py` |

---

## ⚡ Quick Start (5 Minutes)

### 1. Setup Virtual Environment (Python 3.9 - 3.11)
```bash
cd SIH_R2_INITIAL_WAVE_IQ
python -m venv venv

# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Install lightweight dependencies:
pip install -r requirements.txt
```

### 2. Generate Synthetic Test Data (No Internet Needed!)
Run our built-in generator to create test `.iq` and `.wav` files with known parameters:
```bash
python dataset_tools/synthetic_generator.py
```
This generates test signals (BPSK, QPSK, 16-QAM, FM, and DTMF telephone audio) directly on your laptop.

### 3. Start the Backend Server
```bash
cd backend
python -m uvicorn main:app --reload --port 8000
```
Open your browser to:
* **Interactive API Docs (Swagger):** `http://localhost:8000/docs`
* **Alternative Docs (ReDoc):** `http://localhost:8000/redoc`

You can upload a file directly through the `/docs` UI, analyze it, and download the forensic PDF!

---

## 📊 Dataset Usage Guidelines

* **For Offline Testing / Quick Demos:**
  Use `dataset_tools/synthetic_generator.py`. It requires zero downloads and lets you generate signals with custom SNR ($-10\text{ dB}$ to $+30\text{ dB}$) in seconds.
* **For Measured Accuracy (the number we quote):**
  ```bash
  python dataset_tools/accuracy_benchmark.py --trials 20
  ```
  This runs deterministic ground-truth captures end-to-end through the real DSP
  pipeline. Every accuracy figure in the README comes from this command.
* **On RadioML:**
  The RadioML comparison was scaffolded early but never executed, so no
  published-benchmark result is claimed and the downloader has been removed.
  If the team later wants that comparison, add it back **with** the measured
  confusion matrix, not as an unvalidated script.

---

## 🧪 Running Automated Tests

Run pytest to verify that all mathematical calculations (Welch PSD, Cumulants, DTMF, OBW) are functioning with zero errors:
```bash
pytest tests/ -v
```

---

## 📝 Git Commit Rules
When making changes, commit with clear messages:
* `feat(dsp): added cyclostationary CAF calculation`
* `feat(api): added PDF download endpoint`
* `fix(parser): handled int16 edge case in IQ reader`
