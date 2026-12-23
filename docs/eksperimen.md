# Catatan Eksperimen

Skor E1 sampai E12 adalah macro-F1 pada data validasi, seed 42. Waktu latih ada di laporan (Tabel 6) dan bergantung pada perangkat.

| No | Pertanyaan | Perubahan | Awal | Sesudah | Interpretasi dan keputusan |
|---|---|---|---|---|---|
| E1 | Seberapa besar pengaruh jumlah data latih? | `frac=1.0 -> 0.25` | 0,8907 | 0,7780 | Jumlah data menentukan; pakai seluruh data |
| E2 | Apakah pembobotan TF-IDF lebih baik daripada hitungan mentah? | `TfidfVectorizer -> CountVectorizer` | 0,8907 | 0,8677 | TF-IDF dipertahankan |
| E3 | Apakah potongan karakter menambah informasi? | `+ char_wb (3,5)` | 0,8907 | 0,9067 | Skor naik; kandidat iterasi berikutnya, belum diuji pada test |
| E4 | Apa akibat regularisasi L2 yang lebih kuat? | `C=5.0 -> C=0.1` | 0,8907 | 0,6412 | Underfitting; tetap C=5 |
| E5 | Apakah hidden layer kecil sudah cukup? | `unit=128 -> 32` | 0,8888 | 0,8791 | Sedikit turun dengan parameter jauh lebih sedikit; opsi hemat |
| E6 | Bagaimana pengaruh aktivasi terhadap konvergensi? | `relu -> sigmoid` | 0,8888 | 0,8854 | Hampir setara tetapi lebih lambat; tetap ReLU |
| E7 | Apakah SGD setara dengan Adam pada learning rate dan epoch sama? | `adam -> sgd` | 0,8888 | 0,0106 | SGD tidak konvergen pada konfigurasi ini; tetap Adam |
| E8 | Apa yang terjadi bila langkah pembaruan terlalu besar? | `lr=0.003 -> 0.1` | 0,8888 | 0,7220 | Tidak stabil; tetap 0,003 |
| E9 | Bagaimana batch besar memengaruhi waktu, gap, dan skor? | `batch=64 -> 512` | 0,8888 | 0,8881 | Praktis setara; tetap 64 |
| E10 | Apakah dropout mengurangi gap train-validasi? | `dropout=0.3 -> 0.0` | 0,8888 | 0,8874 | Gap train-validasi naik tanpa dropout; tetap 0,3 |
| E11 | Apakah membaca kalimat dua arah berguna? | `Bidirectional -> satu arah` | 0,8869 | 0,8684 | Dua arah lebih baik, waktu latih umumnya lebih lama |
| E12 | Apakah frasa yang lebih panjang membantu? | `kernel=3 -> 5` | 0,8965 | 0,8978 | Selisih tidak bermakna; tetap kernel 3 |
| E13 | Kapan tiket layak dirutekan otomatis? | ambang keyakinan `0 -> 0.8` | cakupan 100%, akurasi 89,4% | cakupan 82,3%, akurasi 96,2% | Pakai 0,8 |
| E14 | Berapa ambang prioritas keamanan? | ambang `0.5 -> 0.15` | precision 0,960, recall 0,938 | precision 0,814, recall 0,992 | Utamakan recall |
| E15 | Apakah hitungan manual sama dengan Keras, dan apakah satu langkah gradient descent menurunkan loss? | forward pass NumPy, `eta=0.1` | loss 1,315 | loss 0,318 | Selisih dengan Keras sekitar 8,9e-8 |
