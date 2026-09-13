# Document 04: Next Steps — Action Plan Leading to Submission
## Practical Milestones, Pitch Preparation, and Final Polish
**WaveScope Signal Intelligence Platform (SIH26147)**

---

## 1. Immediate Next Steps (Priority Ordered)

```
┌──────────────────────────────────────────────────────────────────────────┐
│                             IMMEDIATE ROADMAP                            │
├──────────────────────────────────────────────────────────────────────────┤
│ 1. REAL OFF-AIR CAPTURE VALIDATION                                       │
│    Run the full pipeline on at least one real-world, non-synthetic file  │
│    (e.g., FM broadcast IQ capture or police radio WAV intercept).        │
│                                                                          │
│ 2. PREPARE THE 6-SLIDE HACKATHON PITCH DECK                              │
│    Format into the standard AICTE / SIH template with high-resolution   │
│    screenshots of the radar dashboard and Section 65B PDF report.        │
│                                                                          │
│ 3. ECE FACULTY ADVISOR CONSULTATION                                      │
│    Brief your professor using the vetted 3-question agenda to finalize   │
│    academic review endorsement.                                          │
│                                                                          │
│ 4. LIVE DEMO REHEARSAL & CHEAT SHEET                                     │
│    Practice the 60-second elevator pitch and the live tamper-detection   │
│    demonstration ("watch what happens when I flip one byte in the file").│
│                                                                          │
│ 5. PORTAL SUBMISSION VERIFICATION                                        │
│    Cross-verify final submission rules directly on sih.gov.in dashboard. │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Detailed Milestone Breakdown

### Milestone 1: Off-Air Real Signal Capture Testing
* **Why it matters:** A sharp technical jury from DRDO or NTRO will invariably ask: *"Did you run this only on your own synthetic generator, or on real over-the-air RF captures?"*
* **The Action:**
  1. Obtain a public domain `.iq` or `.wav` recording (e.g. an FM broadcast capture at $98.3\text{ MHz}$ or a standard walkie-talkie burst from [sigidwiki.com](https://www.sigidwiki.com)).
  2. Drop it into the WaveScope UI at `http://localhost:8000`.
  3. Verify that:
     * Center frequency, sample rate, and occupied bandwidth calculate realistically.
     * The constellation diagram and Welch PSD render smoothly without stutter.
     * The demodulator correctly classifies continuous analog audio (`FM_AUDIO`).
     * The Section 65B PDF report compiles with a valid SHA-256 seal.
  4. **Capture high-resolution screenshots of the dashboard**: This will become Slide 4 of your presentation.

---

### Milestone 2: The 6-Slide Competition Pitch Deck
Using the standard SIH slide deck structure:

* **Slide 1: Problem Statement & National Defense Challenge**
  * Current SIGINT bottleneck: manual inspection using foreign, closed-source tools (MATLAB) with per-seat licensing.
  * Lack of automated physical parameter extraction on large, multi-gigabyte forensic captures.
  * Inability of field units on 4GB RAM laptops to conduct real-time triage without cloud connectivity.
* **Slide 2: The WaveScope Indigenous Solution**
  * Automated dual-domain analysis engine for raw `.iq` and `.wav` captures.
  * Extracts 30+ physical RF parameters in under $1.2\text{ seconds}$ completely offline.
  * Section 65B(4) Evidence Act compliant with SHA-256 cryptographic chain of custody.
* **Slide 3: Technical Innovations & Scientific Rigor**
  * *Virtual Memory Mapping (`mmap`):* Constant $<25\text{ MB}$ RAM footprint regardless of file size.
  * *Statistical AMC Anchor:* Fourth-order cumulant invariants ($\kappa_{42}$) that filter Gaussian thermal noise analytically.
  * *Blind FEC Standard Identification:* Dual-parity polynomial syndrome checks recognizing NASA Voyager and GSM standards.
* **Slide 4: Live Tactical Demonstration**
  * High-res screenshot of the dark-mode tactical radar dashboard.
  * Displaying live KPI cards: Modulation, OBW (ITU-R SM.328), CFO, Demodulator State, and Detected Channel Code.
* **Slide 5: Rigorous Empirical Validation & Test Suite**
  * 22 out of 22 automated tests passing ($100\%$ pass rate in $2.59\text{ s}$).
  * BER $= 0.0000$ on BPSK at $15\text{ dB}$ SNR.
  * Dynamic evidence tamper alarm demonstration (active hash re-verification catching byte-level disk alterations).
* **Slide 6: Roadmap & Grand Finale Scaling**
  * *What is built today (Round 2):* Complete Ingest $\to$ Welch PSD $\to$ CFO De-Rotation $\to$ Modulation Classification $\to$ Demodulation $\to$ Blind FEC Standard Recognition $\to$ Forensic PDF.
  * *Post-Selection Grand Finale Roadmap:* Full Viterbi hard/soft decoding, blind block de-interleaving (KS-test method), and live RTL-SDR/USRP hardware streaming.

---

### Milestone 3: ECE Faculty Advisor Briefing Checklist
Schedule a focused 15-minute session with your faculty advisor and ask these three specific technical questions:
1. **Hilbert Transform Analytic Signal:** *"Professor, in our audio instantaneous parameter engine, we use the Hilbert transform strictly to construct the complex analytic signal $z(t) = x(t) + j \mathcal{H}\{x(t)\}$ for envelope and frequency calculation, without assuming minimum phase. Does this formulation meet with your concurrence?"*
2. **Standard Code Benchmarking:** *"For our FEC identification demonstration, we implemented the NASA Deep Space Rate 1/2 $K=7$ standard ($171_8 / 133_8$) and GSM Cellular Rate 1/2 $K=5$ standard ($23_8 / 33_8$) with dual-parity syndrome checks. Is using published international standards generated under channel noise considered optimal for hackathon evaluation?"*
3. **Architecture Review:** *"We established a classical HOC and Welch PSD foundation, using ML strictly as a targeted QAM enhancement rather than an opaque black box. Do you agree that this classical-first posture is more defensible for a defense/NTRO jury?"*

After her confirmation, you can confidently state in the pitch:
> *"The algorithmic decisions in WaveScope were formally reviewed with our ECE department faculty prior to final submission."*

---

### Milestone 4: Final Submission Quality Gate
Before clicking submit on the `sih.gov.in` portal:
1. Verify git repository is up to date: `git status` clean, all commits pushed to GitHub.
2. Run pytest suite once more: `python -m pytest tests/ -v` (confirm 22/22 pass).
3. Ensure the project README contains quick-start setup instructions for evaluators (`pip install -r requirements.txt` followed by `uvicorn backend.main:app`).
