"""Mengunduh BANKING77 (PolyAI, CC BY 4.0) ke folder root repository."""
from pathlib import Path
from urllib.request import urlretrieve

BASE = "https://raw.githubusercontent.com/PolyAI-LDN/task-specific-datasets/master/banking_data/"
ROOT = Path(__file__).resolve().parents[1]

for nama in ("train.csv", "test.csv"):
    urlretrieve(BASE + nama, ROOT / nama)
    print("Tersimpan:", ROOT / nama)
