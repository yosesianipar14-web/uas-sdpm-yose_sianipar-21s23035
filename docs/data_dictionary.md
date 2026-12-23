# Data Dictionary

## Kolom

| Kolom | Tipe | Asal | Definisi |
|---|---|---|---|
| `text` | string | asli | Pertanyaan nasabah berbahasa Inggris |
| `category` | string | asli | Target: 1 dari 77 intent, label dari penerbit |
| `bersih` | string | turunan | `text` huruf kecil, hanya a-z, 0-9, apostrof, dan spasi |
| `n_kata` | integer | turunan | Jumlah kata pada `bersih` |

Unit observasi: satu pertanyaan nasabah. Wilayah dan periode data tidak dicantumkan penerbit (publikasi 2020).

## Jumlah baris

| Bagian | Baris |
|---|---|
| Train asli | 10.003 |
| Train setelah pembersihan | 9.947 |
| Latih | 8.454 |
| Validasi | 1.493 |
| Test resmi | 3.080 |

## Kualitas data

- Nilai kosong: 0.
- Duplikat train setelah normalisasi: 31. Teks train yang juga ada di test: 25.
- Panjang tiket: rata-rata 12 kata, median 10, maksimum 79. Sekitar 9,3% lebih dari 22 kata dan dipertahankan.
- Rasio kelas terbanyak terhadap tersedikit: 5,3.
- Intent keamanan: 8,6% data train.

## Intent keamanan

`compromised_card`, `lost_or_stolen_card`, `lost_or_stolen_phone`, `card_swallowed`, `card_payment_not_recognised`, `cash_withdrawal_not_recognised`, `direct_debit_payment_not_recognised`

## Keterbatasan

Bahasa Inggris, satu domain, distribusi kelas bukan lalu lintas nyata, tidak ada atribut demografis, identitas nasabah, maupun waktu.
