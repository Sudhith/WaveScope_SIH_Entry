"""
WaveScope Public Dataset Fetcher (RadioML 2016.10a & 2018.01a)
Downloads and extracts standard open RF benchmarks for academic validation.
"""

import os
import sys
import tarfile
import urllib.request
from pathlib import Path

DATASET_DIR = Path(__file__).resolve().parent / "downloads"

RADIOML_2016_URL = "http://opendata.deepsig.io/datasets/2016.10/RML2016.10a.tar.bz2"
RADIOML_2016_FILE = "RML2016.10a.tar.bz2"


def download_radioml_2016(dest_dir: Path = DATASET_DIR) -> Path:
    """
    Downloads and unpacks RadioML 2016.10a (approx 500 MB).
    Contains 220,000 examples across 11 modulation classes from -20 dB to +18 dB SNR.
    """
    dest_dir.mkdir(parents=True, exist_ok=True)
    archive_path = dest_dir / RADIOML_2016_FILE
    target_pickle = dest_dir / "RML2016.10a_dict.pkl"

    if target_pickle.exists():
        print(f"✅ RadioML 2016.10a already exists at: {target_pickle}")
        return target_pickle

    if not archive_path.exists():
        print(f"📥 Downloading RadioML 2016.10a from {RADIOML_2016_URL}...")
        print("Note: This requires an active internet connection (approx 500 MB).")

        def progress(block_num, block_size, total_size):
            read = block_num * block_size
            if total_size > 0:
                percent = read / total_size * 100
                sys.stdout.write(f"\rDownloading: {percent:.1f}% ({read / 1e6:.1f}/{total_size / 1e6:.1f} MB)")
                sys.stdout.flush()

        try:
            urllib.request.urlretrieve(RADIOML_2016_URL, archive_path, reporthook=progress)
            print("\n✅ Download complete.")
        except Exception as e:
            print(f"\n❌ Download failed: {e}")
            print("💡 For offline hackathon setups, use 'dataset_tools/synthetic_generator.py' to generate test data instantly without internet!")
            raise

    print("📦 Extracting archive...")
    with tarfile.open(archive_path, "r:bz2") as tar:
        tar.extractall(path=dest_dir)
    print(f"✅ Extraction complete. Ready at: {target_pickle}")
    return target_pickle


if __name__ == "__main__":
    download_radioml_2016()
