# Perutean Tiket Layanan Perbankan Digital dengan Klasifikasi Intent

UAS Sains Data dan Pembelajaran Mesin (21S4104), Jalur B: Digital/Jasa

| Nama | NIM | Kelas |
|---|---|---|
| Yose Jan Petra Sianipar | 21S23035 | 14MR2 |

## Deskripsi masalah

Pada skenario layanan bantuan sebuah bank digital, triase tiket dilakukan manual sehingga respons melambat dan tiket berisiko keamanan dapat tenggelam di antrean umum. Proyek ini mengklasifikasikan pertanyaan nasabah ke 77 intent beserta skor keyakinannya untuk mendukung tiga keputusan: perutean otomatis, antrean prioritas keamanan, dan kapasitas petugas.

## Tautan

- [Google Colab](https://colab.research.google.com/drive/1oJwLImAUDpEQOudreyd8sZIc5Cin1R57?usp=sharing)
- [Video demonstrasi](https://youtu.be/3swOG2ewplA)
- [Laporan PDF](reports/21S23035_Yose_Sianipar_UAS_SDPM_Laporan.pdf)
- [Slide presentasi](reports/21S23035_Yose_Sianipar_UAS_SDPM_Slide_Presentasi.pdf)
- [Dashboard (Excel)](dashboard/21S23035_Yose_Sianipar_UAS_SDPM_Dashboard.xlsx)

## Sumber data

[BANKING77](https://github.com/PolyAI-LDN/task-specific-datasets) oleh PolyAI (Casanueva dkk., 2020), lisensi CC BY 4.0, diakses 21 Desember 2026. Data asli: 10.003 baris train dan 3.080 baris test. Dataset tidak disimpan di repository; unduh dengan `scripts/unduh_data.py`. Rincian ada di [data dictionary](docs/data_dictionary.md).

## Metode utama

- Normalisasi teks, lalu membuang 31 duplikat train dan 25 teks train yang juga ada di test.
- Train dibagi stratified 85/15 (8.454 latih, 1.493 validasi, seed 42). Test resmi hanya untuk evaluasi akhir.
- Vectorizer dan kosakata hanya dipelajari dari data latih.
- Empat model: Logistic Regression (TF-IDF), MLP, CNN 1D, BiGRU.
- Komponen manual: forward pass MLP dengan NumPy dan satu langkah gradient descent.
- Model dipilih berdasarkan macro-F1 validasi.

## Hasil

| Model | Macro-F1 validasi | Macro-F1 test | Akurasi test | Parameter |
|---|---|---|---|---|
| LogReg TF-IDF | 0,8907 | 0,8830 | 0,8828 | 308.077 |
| MLP | 0,8888 | 0,8928 | 0,8925 | 522.061 |
| **CNN 1D (dipilih)** | **0,8965** | 0,8909 | 0,8912 | 180.685 |
| BiGRU | 0,8869 | 0,8782 | 0,8782 | 186.349 |

MLP sedikit lebih tinggi pada test, tetapi pilihan tidak diubah karena pemilihan model dilakukan pada validasi.

| Keputusan | Aturan | Hasil pada test |
|---|---|---|
| Perutean otomatis | keyakinan maksimum ≥ 0,8 | cakupan 83,4%, akurasi 96,3% |
| Prioritas keamanan | jumlah probabilitas 7 intent keamanan ≥ 0,15 | precision 85,7%, recall 96,1% (FN 11, FP 45) |
| Kapasitas petugas | simulasi 1.000 tiket per hari | 8,8 sampai 18,3 jam petugas per hari (bukan dampak terukur) |

## Ringkasan eksperimen

Lima belas eksperimen (E1 sampai E15), rinciannya di [docs/eksperimen.md](docs/eksperimen.md). Temuan utama:

- Memakai 25% data menurunkan macro-F1 dari 0,8907 ke 0,7780.
- Regularisasi terlalu kuat (C=0,1), SGD pada lr 0,003, dan learning rate 0,1 menurunkan skor secara tajam.
- Menambah n-gram karakter pada baseline menghasilkan skor validasi tertinggi (0,9067). Konfigurasi ini belum diuji pada test.

## Cara menjalankan

Memakai Python 3.12. Jalankan semua perintah dari folder root repository.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/unduh_data.py
python src/21S23035_Yose_Sianipar_UAS_SDPM_Kode_Python.py
```

Skrip utama menimpa isi `artefak/`. Untuk mencoba model yang sudah tersimpan:

```bash
python scripts/muat_model.py "I lost my card yesterday"
```

Petunjuk lengkap ada di [docs/reproduksi.md](docs/reproduksi.md).

## Struktur repository

```
├── README.md
├── requirements.txt
├── notebooks/      notebook utama (.ipynb)
├── src/            kode Python (.py)
├── scripts/        unduh data dan muat model
├── data/           keterangan sumber data
├── artefak/        model, kosakata, grafik, hasil.json
├── dashboard/      workbook Excel
├── reports/        laporan dan slide (PDF)
└── docs/           dokumentasi teknis, eksperimen, referensi, draf LinkedIn
```

## Keterbatasan

- Data berbahasa Inggris, satu domain, dan bukan lalu lintas tiket nyata.
- Satu seed dan satu split; selisih di bawah sekitar 0,005 tidak dianggap bermakna.
- Probabilitas belum dikalibrasi.
- Belum ada deteksi teks di luar domain, split berbasis waktu, maupun uji keadilan antar kelompok.

Model ini untuk keperluan akademik. Rekomendasinya adalah uji terbatas dalam mode saran (shadow mode), bukan otomasi penuh.

## Referensi

Lihat [docs/referensi.md](docs/referensi.md).
