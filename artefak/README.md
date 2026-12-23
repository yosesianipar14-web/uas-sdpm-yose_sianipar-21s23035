# Artefak Model

Berkas di folder ini dihasilkan oleh kode di `src/` (jalan ulang 23 Desember 2026, seed 42).

| Berkas | Isi |
|---|---|
| `cnn1d.keras` | Model utama (CNN 1D) |
| `mlp.keras`, `bigru.keras` | Model pembanding |
| `baseline_tfidf.joblib` | Vectorizer TF-IDF, daftar kelas, Logistic Regression |
| `vocab_sekuens.json` | Kosakata untuk CNN 1D dan BiGRU |
| `hasil.json` | Catatan eksperimen dan metrik |
| `*.png` | Grafik EDA dan kurva belajar |

## Cara memuat

Dari folder root: `python scripts/muat_model.py "I lost my card yesterday"`

- MLP: `keras.models.load_model("artefak/mlp.keras")`, input berupa TF-IDF dari `tfidf` di berkas joblib.
- Baseline: `d = joblib.load("artefak/baseline_tfidf.joblib")`, lalu `d["baseline"].predict(d["tfidf"].transform(teks))`.
- Teks harus dinormalisasi dengan fungsi `bersih` sebelum diproses.

## Batasan penggunaan

- Hanya untuk pertanyaan berbahasa Inggris pada domain perbankan di BANKING77.
- Model selalu memilih salah satu dari 77 intent, termasuk untuk teks di luar domain.
- Jangan memakai keluaran untuk memblokir kartu atau tindakan berisiko tanpa verifikasi manusia.
- `joblib` memakai pickle. Muat hanya berkas dari sumber yang dipercaya.
