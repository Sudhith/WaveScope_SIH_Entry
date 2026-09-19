# 📐 WaveScope: White & Black Theme Architecture & Flow Diagrams
## *Minimalist, High-Contrast Architecture Blueprints & Flowcharts for Canva Design*
### **Theme:** Pure White Background (`#FFFFFF`) & Sharp Black Text / Lines (`#000000`)
### **Assets Folder:** [`PPT PLAN/assets/`](file:///c:/Users/saisu/OneDrive/Desktop/SIH_R2_INITIAL_WAVE_IQ/PPT%20PLAN/assets/)

---

## 🖼️ Generated High-Res Visual Diagrams (White & Black Theme)

The following three production-grade, 8K architecture and flow diagrams have been generated specifically for your **White and Black theme**, saved locally in `PPT PLAN/assets/`:

| Slide | File Name | Diagram Description & Purpose |
| :---: | :--- | :--- |
| **Slide 4** | [`slide4_architecture_pipeline_white.jpg`](file:///c:/Users/saisu/OneDrive/Desktop/SIH_R2_INITIAL_WAVE_IQ/PPT%20PLAN/assets/slide4_architecture_pipeline_white.jpg) | **End-to-End 7-Stage DSP Pipeline:** Antenna & ADC ➔ Ingestion & SHA-256 ➔ Welch PSD Periodogram & Noise Meter ➔ Blind CFO De-rotation ➔ Cumulant AMC Constellations ➔ Symbol Clock Recovery Eye Diagram ➔ MMSE Equalizer & Decision Slicer ➔ Section 65B Legal Certificate with Padlock Seal. Clean white background with sharp black lines. |
| **Slide 4 / 2** | [`slide4_dual_routing_white.jpg`](file:///c:/Users/saisu/OneDrive/Desktop/SIH_R2_INITIAL_WAVE_IQ/PPT%20PLAN/assets/slide4_dual_routing_white.jpg) | **Dual-Domain Ingestion & Intelligent Routing Flow:** How `.iq` and `.wav` files enter the system, pass through the central decision diamond (*Channel Power Parity & Cross-Correlation Orthogonality*), split into Branch A (RF Pipeline) and Branch B (Audio Goertzel/CTCSS Engine), and merge into the Section 65B Forensic Docket. |
| **Slide 6** | [`slide6_errc_grid_white.jpg`](file:///c:/Users/saisu/OneDrive/Desktop/SIH_R2_INITIAL_WAVE_IQ/PPT%20PLAN/assets/slide6_errc_grid_white.jpg) | **Blue Ocean Strategy ERRC 2×2 Matrix:** High-contrast minimalist black & white grid showing ELIMINATE, REDUCE, RAISE, CREATE with sharp charcoal header banners. |

---

## 🎨 White & Black Theme Design System (Canva Guide)

Designing on a white background requires **crisp contrast, disciplined typography, and structured border weights** to look like an elite engineering blueprint:

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              WHITE & BLACK PALETTE SPECIFICATION                                │
├─────────────────────────┬──────────────┬────────────────────────────────────────────────────────┤
│ Element Type            │ Hex Code     │ Visual Function / Purpose                              │
├─────────────────────────┼──────────────┼────────────────────────────────────────────────────────┤
│ **Background Canvas**   │ `#FFFFFF`    │ Pure Crisp White (Clean, Architectural, Minimalist)    │
│ **Secondary Surface**   │ `#F8FAFC`    │ Light Slate (Used for subtle background panels/cards)  │
│ **Card Stroke / Border**│ `#000000`    │ 1.5px Solid Black Border (or `#CBD5E1` for soft cards) │
│ **Primary Headings**    │ `#000000`    │ Heavy Black (Montserrat / Inter Black / Helvetica Bold)│
│ **Secondary Text**      │ `#334155`    │ Deep Charcoal Slate (Highly readable body text)        │
│ **Muted Metadata**      │ `#64748B`    │ Neutral Slate Gray (Timestamps, file sizes, subtitles) │
│ **Dark Pill Badges**    │ `#000000`    │ Solid Black fill with Pure White text (`#FFFFFF`)      │
│ **Light Pill Badges**   │ `#F1F5F9`    │ Off-white pill with 1px black border and black text    │
└─────────────────────────┴──────────────┴────────────────────────────────────────────────────────┘
```

---

## 📊 Diagram 1: Master 7-Stage End-to-End Processing Flow

* **Where to place in Canva:** Center of **Slide 4 (Technical Approach)**.
* **Image Asset to drag & drop:** [`PPT PLAN/assets/slide4_architecture_pipeline_white.jpg`](file:///c:/Users/saisu/OneDrive/Desktop/SIH_R2_INITIAL_WAVE_IQ/PPT%20PLAN/assets/slide4_architecture_pipeline_white.jpg)
* **Dimensions in Canva:** `1720 × 920 px` centered on slide.

### 📐 Editable Mermaid Flowchart (For Copy-Paste or Live Edit):

```mermaid
flowchart LR
    subgraph S1 ["1. Ingestion & Hashing"]
        A["Raw Signal\n(.iq / .wav)"] --> B["Memory-Mapped\nStream Ingestion"]
        B --> C["SHA-256\nTamper Seal"]
    end

    subgraph S2 ["2. Spectral Density"]
        C --> D["Welch PSD\nHann Windowing"]
        D --> E["Min-Statistics\nNoise Floor Tracker"]
    end

    subgraph S3 ["3. CFO Elimination"]
        E --> F["M-th Power\nSpectral Line Peak"]
        F --> G["Carrier De-rotation\nx[n] · e^(-j2πΔfn)"]
    end

    subgraph S4 ["4. Cumulant AMC"]
        G --> H["Fourth-Order\nCumulant Tensor κ42"]
        H --> I["Swami-Mendel\n0 dB De-biasing"]
    end

    subgraph S5 ["5. Clock Recovery"]
        I --> J["Squared-Envelope\nAutocorrelation"]
        J --> K["Baud & SPS Lock\nEye Diagram Center"]
    end

    subgraph S6 ["6. MMSE & Slicing"]
        K --> L["Symbol-Spaced\nT/1 Equalizer"]
        L --> M["Gray Decision Slicer\nSoft LLR Generation"]
    end

    subgraph S7 ["7. Extraction & Legal"]
        M --> N["8-Phase Slicer\nASCII & Shannon H(X)"]
        N --> O["Section 65B BSA\nForensic Certificate"]
    end

    style S1 fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    style S2 fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    style S3 fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    style S4 fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    style S5 fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    style S6 fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    style S7 fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
```

---

## 📊 Diagram 2: Dual-Domain Ingestion & Routing Flowchart

* **Where to place in Canva:** **Slide 2 (Solution)** or lower half of **Slide 4**.
* **Image Asset to drag & drop:** [`PPT PLAN/assets/slide4_dual_routing_white.jpg`](file:///c:/Users/saisu/OneDrive/Desktop/SIH_R2_INITIAL_WAVE_IQ/PPT%20PLAN/assets/slide4_dual_routing_white.jpg)
* **Purpose:** Proves to ECE and software evaluators that WaveScope handles BOTH `.iq` binary files and `.wav` audio captures seamlessly through intelligent channel orthogonality detection.

### 📐 Editable Mermaid Flowchart:

```mermaid
flowchart TD
    IN["Raw File Upload (.iq or .wav)"] --> TYPE{"File Extension / Container?"}

    TYPE -->|"Binary .IQ Capture"| IQ_ING["Read Complex Float / Int\n(cf32_le, ci16_le, cu8)"]
    TYPE -->|"Audio .WAV File"| WAV_ING["WAV Header Parser\nChannels, Sample Rate, Bits"]

    WAV_ING --> STEREO{"Stereo (2 Channels)?"}
    STEREO -->|"No (Mono 1-Ch)"| AUDIO_PIPE["Audio Analysis Pipeline"]
    STEREO -->|"Yes (2-Ch Stereo)"| ORTHO{"Channel Power Parity < 2.5 dB\nAND Cross-Corr |ρ| < 0.35?"}

    ORTHO -->|"YES: True SDR Baseband"| CONVERT["Reconstruct Complex IQ\nZ = L + j·R"] --> RF_PIPE["RF Signal Processing Pipeline"]
    ORTHO -->|"NO: Natural Stereo Audio"| AUDIO_PIPE

    IQ_ING --> RF_PIPE

    subgraph RF_PIPE ["Branch A: RF Signal Processing Pipeline"]
        direction TB
        R1["Welch PSD & 99% Occupied BW"] --> R2["CFO Frequency De-rotation"]
        R2 --> R3["Swami-Mendel Cumulant AMC (BPSK/QPSK/16QAM/FM)"]
        R3 --> R4["Symbol-Spaced T/1 MMSE Equalizer"]
        R4 --> R5["8-Phase Blind Telemetry Slicer & Shannon Entropy"]
    end

    subgraph AUDIO_PIPE ["Branch B: Audio & Tactical Baseband Engine"]
        direction TB
        A1["ITU-T Q.23 Goertzel 8-Tone Filter Banks (DTMF)"]
        A2["Sub-audible Parabolic Peak Tracker (CTCSS Squelch)"]
        A3["Zero-Crossing Rate (ZCR) & Audio Pitch Profiler"]
    end

    R5 --> OUT["Unified Forensic Evidence Docket (Section 65B BSA 2023 & SHA-256)"]
    A1 --> OUT
    A2 --> OUT

    style IN fill:#000000,stroke:#000000,color:#ffffff
    style OUT fill:#000000,stroke:#000000,color:#ffffff
    style TYPE fill:#f1f5f9,stroke:#000000,stroke-width:1.5px,color:#000000
    style STEREO fill:#f1f5f9,stroke:#000000,stroke-width:1.5px,color:#000000
    style ORTHO fill:#f1f5f9,stroke:#000000,stroke-width:1.5px,color:#000000
    style RF_PIPE fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    style AUDIO_PIPE fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
```

---

## 📊 Diagram 3: Cumulant Modulation Classification Decision Tree

* **Where to place in Canva:** Side card on **Slide 4** or **Slide 6**.
* **Purpose:** Shows the exact mathematical logic of how WaveScope separates BPSK, QPSK, 16-QAM, FM, and pure Noise without neural guesswork.

### 📐 Decision Tree Logic (In White & Black Style):

```
                                      [ INGESTED BASEBAND SAMPLES x[n] ]
                                                      │
                                                      ▼
                                         [ COMPUTE PHYSICAL METRICS ]
                                        • Envelope Kurtosis: env_kurt
                                        • Normalized Cumulant: κ42
                                        • Circularity: ζ = |C20| / C21
                                                      │
                                                      ▼
                                       ┌─────────────────────────────┐
                                       │    STAGE 0: NOISE GATE      │
                                       │ env_kurt ≥ 2.6 & |κ42| < 0.12│
                                       └──────────────┬──────────────┘
                                                      │
                                         YES ─────────┴───────── NO
                                          │                       │
                                          ▼                       ▼
                                  [ OUTPUT: NOISE ]    ┌─────────────────────┐
                                  Refusal Contract:    │  STAGE 1: FM GATE   │
                                  Suppress Baud/Bits   │ FM Conf > 0 & ζ<0.3 │
                                                       └──────────┬──────────┘
                                                                  │
                                                     YES ─────────┴───────── NO
                                                      │                       │
                                                      ▼                       ▼
                                               [ OUTPUT: FM ]        ┌──────────────────┐
                                               Analog Voice          │ STAGE 2: BPSK    │
                                               No Digital Slicing    │ ζ > 0.35 & κ42<-1.4
                                                                     └────────┬─────────┘
                                                                              │
                                                                 YES ─────────┴───────── NO
                                                                  │                       │
                                                                  ▼                       ▼
                                                          [ OUTPUT: BPSK ]    ┌───────────────────────┐
                                                          Real-Axis Slicing   │ STAGE 3: QPSK vs 16QAM│
                                                          1 Bit / Symbol      │ Apply Swami-Mendel    │
                                                                              │ SNR De-biasing Formula│
                                                                              └───────────┬───────────┘
                                                                                          │
                                                                          ┌───────────────┴───────────────┐
                                                                          ▼                               ▼
                                                                  [ OUTPUT: QPSK ]               [ OUTPUT: 16-QAM ]
                                                                 Constant Modulus                Multi-Ring Lattice
                                                                  2 Bits / Symbol                 4 Bits / Symbol
```

---

## 📊 Diagram 4: Blue Ocean Strategy ERRC Grid (White & Black)

* **Where to place in Canva:** Center of **Slide 6 (Impact & Novelty)**.
* **Image Asset to drag & drop:** [`PPT PLAN/assets/slide6_errc_grid_white.jpg`](file:///c:/Users/saisu/OneDrive/Desktop/SIH_R2_INITIAL_WAVE_IQ/PPT%20PLAN/assets/slide6_errc_grid_white.jpg)
* **Dimensions in Canva:** `1500 × 800 px`.

### Visual Structure in White & Black Theme:
```
┌───────────────────────────────────────────────┬───────────────────────────────────────────────┐
│                   ELIMINATE                   │                    REDUCE                     │
│               [Solid Black Bar]               │               [Solid Black Bar]               │
├───────────────────────────────────────────────┼───────────────────────────────────────────────┤
│ • Black-box neural hallucinations on noise    │ • Analysis latency from 45 mins to <100 ms    │
│ • GPU hardware & CUDA VRAM dependencies       │ • Foreign defense software costs by 85%       │
│ • Cloud network dependencies in field outposts│ • False alarms diverting frontline troops     │
│ • Manual baud rate & center frequency guessing│ • Evidence dismissal rates in courtrooms      │
├───────────────────────────────────────────────┼─────────────────────────────────────────────-─┤
│                     RAISE                     │                    CREATE                     │
│               [Solid Black Bar]               │               [Solid Black Bar]               │
├───────────────────────────────────────────────┼───────────────────────────────────────────────┤
│ • Low-SNR sensitivity down to 0 dB and 2 dB   │ • Automated Section 65B statutory certificate │
│ • Mathematical auditability under cross-exam  │ • Zero-config 8-phase blind ASCII text slicer │
│ • Sovereign Indian defense IP ownership       │ • Automatic SDR stereo quadrature IQ routing  │
│ • Processing throughput (250 MB in 3.1s)      │ • Information-Theoretic Refusal on static     │
└───────────────────────────────────────────────┴───────────────────────────────────────────────┘
```

---

## 💡 Practical Canva Construction Tips (White & Black Theme)

1. **Avoid Grey "Mud":** Keep backgrounds pure `#FFFFFF`. Use `#F8FAFC` only for card interiors to create subtle depth without looking dirty.
2. **Use Strong Typographic Hierarchy:**
   - Slide Number: `01 / 07` in `Fira Code` (Top Right or Bottom Right, 18pt, `#64748B`).
   - Section Eyebrow: `TECHNICAL ARCHITECTURE` (14pt, Bold, All Caps, Letter-spacing: +2px, `#000000`).
   - Main Slide Title: `7-Stage Deterministic DSP Pipeline` (36pt, Bold, `#000000`).
3. **Card Styling in Canva:**
   - Shape: Rounded Rectangle (`Corner Radius: 12px`).
   - Fill: `#FFFFFF`.
   - Border: `1.5px Solid Black (#000000)`.
   - Shadow: Soft drop shadow (`Color: #000000, Blur: 16, Transparency: 6%, Offset: 4`).
4. **Pill Badges in Canva:**
   - Add a rounded pill shape with a solid black fill `#000000`, and place bold white text `#FFFFFF` inside. This creates high-contrast visual anchors that judges can scan in seconds.
