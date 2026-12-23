"""Memuat model utama (CNN 1D) dan memprediksi intent sebuah pertanyaan berbahasa Inggris.

Pemakaian:  python scripts/muat_model.py "I lost my card yesterday"
"""
import json
import re
import sys
from pathlib import Path

import joblib
import keras
import numpy as np
from keras import layers

ARTEFAK = Path(__file__).resolve().parents[1] / "artefak"
AMBANG, AMBANG_PRIO = 0.8, 0.15
KEAMANAN = ["compromised_card", "lost_or_stolen_card", "lost_or_stolen_phone", "card_swallowed",
            "card_payment_not_recognised", "cash_withdrawal_not_recognised",
            "direct_debit_payment_not_recognised"]


def bersih(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9' ]", " ", s.lower())).strip()


def muat():
    # joblib memakai pickle: muat hanya berkas dari sumber yang dipercaya.
    kelas = joblib.load(ARTEFAK / "baseline_tfidf.joblib")["kelas"]
    vocab = json.loads((ARTEFAK / "vocab_sekuens.json").read_text(encoding="utf-8"))
    # Dua entri pertama ('' dan '[UNK]') ditambahkan otomatis oleh Keras.
    tok = layers.TextVectorization(output_sequence_length=40, standardize=None, vocabulary=vocab[2:])
    return keras.models.load_model(ARTEFAK / "cnn1d.keras"), tok, kelas


def probabilitas(teks, model, tok):
    urutan = np.array(tok(np.array([bersih(t) for t in teks])))
    return model.predict(urutan, verbose=0)


if __name__ == "__main__":
    pesan = " ".join(sys.argv[1:]) or "I lost my card yesterday"
    model, tok, kelas = muat()
    p = probabilitas([pesan], model, tok)[0]
    skor_aman = float(sum(p[list(kelas).index(k)] for k in KEAMANAN))
    print("Pesan              :", pesan)
    print("Intent             :", kelas[p.argmax()])
    print(f"Keyakinan          : {p.max():.3f}")
    print("Perutean           :", "otomatis" if p.max() >= AMBANG else "diperiksa petugas")
    print(f"Prioritas keamanan : {'YA' if skor_aman >= AMBANG_PRIO else 'tidak'} (skor {skor_aman:.3f})")
