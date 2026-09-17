"""
WaveScope AMC Accuracy Benchmark (reproducible, offline)
Generates ground-truth synthetic captures with the same engine used for demos
and measures end-to-end modulation classification accuracy through the FULL
pipeline (analyze_iq_signal on the sample stream).

Usage:
    python dataset_tools/accuracy_benchmark.py [--trials 20] [--symbols 4000]

Results are printed as a per-cell accuracy table plus the headline number.
"""

import sys
import argparse
import numpy as np
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))
sys.path.insert(0, str(ROOT_DIR))

from app.core.dsp.iq_analyzer import analyze_iq_signal
from dataset_tools.synthetic_generator import SyntheticSignalGenerator

BENCHMARK_SEED = 20260917  # fixed for reproducibility


def run_benchmark(trials: int = 20, symbols: int = 4000, sps: int = 8) -> dict:
    gen = SyntheticSignalGenerator(sample_rate=2_000_000.0)
    snr_grid = [0.0, 5.0, 10.0, 20.0]
    mods = [
        ("BPSK", lambda snr: gen.generate_bpsk(num_symbols=symbols, sps=sps, snr_db=snr)),
        ("QPSK", lambda snr: gen.generate_qpsk(num_symbols=symbols, sps=sps, snr_db=snr)),
        ("16-QAM", lambda snr: gen.generate_16qam(num_symbols=symbols, sps=sps, snr_db=snr)),
    ]

    np.random.seed(BENCHMARK_SEED)
    results = {}
    total = 0
    correct = 0

    for mod, fn in mods:
        for snr in snr_grid:
            hits = 0
            preds = {}
            for _ in range(trials):
                sig, _ = fn(snr)
                r = analyze_iq_signal(sig, sample_rate=2_000_000.0)
                m = r["summary"]["modulation_candidate"]
                preds[m] = preds.get(m, 0) + 1
                if m == mod:
                    hits += 1
            results[(mod, snr)] = (hits, trials, preds)
            total += trials
            correct += hits

    print("=" * 72)
    print("WaveScope AMC Accuracy Benchmark (deterministic, seed "
          f"{BENCHMARK_SEED})")
    print(f"Trials per cell: {trials} | {symbols} symbols | sps {sps} | AWGN")
    print("=" * 72)
    for (mod, snr), (hits, trials, preds) in results.items():
        pred_str = ", ".join(f"{k} x{v}" for k, v in sorted(preds.items()))
        print(f"  {mod:8s} @ {snr:5.1f} dB : {hits:3d}/{trials}  ({100*hits/trials:5.1f}%)   [{pred_str}]")
    print("-" * 72)
    print(f"  OVERALL END-TO-END AMC ACCURACY: {correct}/{total} = {100*correct/total:.1f}%")
    print("=" * 72)
    return {"overall_pct": 100.0 * correct / total, "cells": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="WaveScope AMC benchmark")
    parser.add_argument("--trials", type=int, default=20)
    parser.add_argument("--symbols", type=int, default=4000)
    args = parser.parse_args()
    run_benchmark(trials=args.trials, symbols=args.symbols)
