# Draf LinkedIn (untuk pemeriksaan, belum dipublikasikan)

**Merutekan tiket layanan bank digital dengan klasifikasi intent**

Untuk UAS Sains Data dan Pembelajaran Mesin di Institut Teknologi Del, saya membangun klasifikasi 77 intent pertanyaan nasabah memakai dataset publik BANKING77 (PolyAI, CC BY 4.0).

Metode: membandingkan Logistic Regression, MLP, CNN 1D, dan BiGRU, menjalankan 15 eksperimen, serta menghitung ulang forward pass dengan NumPy.

Hasil pada data test:
- CNN 1D (dipilih dari skor validasi): macro-F1 0,891
- Dengan ambang keyakinan 0,8: 83,4% tiket dapat dirutekan otomatis, akurasi 96,3%
- Antrean prioritas keamanan: recall 96,1%, precision 85,7%

Pelajaran utama: jumlah data, representasi fitur, dan optimisasi berpengaruh jauh lebih besar daripada kerumitan arsitektur.

Batasannya: data berbahasa Inggris dan bukan tiket operasional, satu seed, serta probabilitas belum dikalibrasi. Langkah yang saya rekomendasikan adalah uji dalam mode saran, dengan petugas tetap memutuskan.

Repository: https://github.com/yosesianipar14-web/uas-sdpm-yose_sianipar-21s23035

#DataScience #MachineLearning #DeepLearning #NLP
