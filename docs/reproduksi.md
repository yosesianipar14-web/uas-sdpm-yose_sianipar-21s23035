# Dokumentasi Teknis dan Reproduksi

## Lingkungan

- Python 3.12.3, CPU, `OMP_NUM_THREADS=1`, seed 42
- TensorFlow 2.22.0, Keras 3.16.0, scikit-learn 1.9.1
- Versi pustaka lain dikunci di `requirements.txt` sesuai lingkungan jalan ulang

## Konfigurasi

| Model | Susunan | Pelatihan |
|---|---|---|
| LogReg | TF-IDF 1-2 gram, 4.000 fitur, `min_df=2`, `sublinear_tf` | `C=5`, `max_iter=200` |
| MLP | Dense 128 ReLU, Dropout 0,3, softmax 77 | Adam 0,003, batch 64 |
| CNN 1D | Embedding 64, Conv1D 128 (kernel 3), GlobalMaxPool, Dropout 0,3 | Adam 0,003, batch 64 |
| BiGRU | Embedding 64, BiGRU 48, GlobalMaxPool, Dropout 0,3 | Adam 0,005, batch 64 |

Model neural: maksimum 15 epoch, early stopping pada `val_loss` (patience 2, bobot terbaik dipulihkan). Sekuens 40 token, `max_tokens=3000` (kosakata terbentuk 2.282).

Ambang keputusan: perutean otomatis 0,8; prioritas keamanan 0,15.

## Langkah

1. `pip install -r requirements.txt`
2. `python scripts/unduh_data.py`
3. `OMP_NUM_THREADS=1 python src/21S23035_Yose_Sianipar_UAS_SDPM_Kode_Python.py`

Di Windows PowerShell: `$env:OMP_NUM_THREADS=1` sebelum menjalankan skrip.

## Catatan reproduksi

- Jalan ulang saat penyusunan repository (23 Desember 2026, Python 3.12.3, CPU) menghasilkan metrik model, eksperimen, dan ambang yang sama dengan keluaran notebook.
- Waktu latih berbeda antar perangkat dan antar jalan. Angka waktu di laporan, notebook, dan `artefak/hasil.json` karena itu tidak sama.
- Perangkat atau versi pustaka lain dapat menghasilkan angka yang sedikit berbeda.
