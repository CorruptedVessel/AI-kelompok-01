# Audit Fairness Model

## 1. Tujuan Audit

Audit fairness dilakukan untuk mengevaluasi perbedaan performa model prediksi keterlambatan pengembalian buku pada setiap jenis anggota perpustakaan.

Kelompok yang diperiksa terdiri atas mahasiswa, dosen, dan staf. Evaluasi menggunakan indikator Recall, False Positive Rate (FPR), False Negative (FN), dan False Positive (FP).

Audit tambahan juga dilakukan untuk mengetahui pengaruh penggunaan fitur `jarak_km` terhadap performa model.

## 2. Kelompok yang Diaudit

| No. | Jenis Anggota | Jumlah Data |
| --- | ------------- | ----------: |
| 1   | Mahasiswa     |         940 |
| 2   | Dosen         |         150 |
| 3   | Staf          |         110 |
|     | **Total**     |   **1.200** |

Jumlah data setiap kelompok tidak seimbang. Mahasiswa merupakan kelompok dengan jumlah transaksi terbesar, sedangkan staf merupakan kelompok dengan jumlah transaksi terkecil.

## 3. Indikator Audit

Audit menggunakan indikator berikut:

- **Recall:** Kemampuan model mengenali transaksi yang benar-benar terlambat.
- **False Positive Rate (FPR):** Proporsi transaksi yang sebenarnya tidak terlambat, tetapi diprediksi terlambat.
- **False Negative (FN):** Jumlah transaksi yang sebenarnya terlambat, tetapi diprediksi tidak terlambat.
- **False Positive (FP):** Jumlah transaksi yang sebenarnya tidak terlambat, tetapi diprediksi terlambat.

Selisih Recall dihitung dengan mengurangi Recall tertinggi dengan Recall terendah antarkelompok.

## 4. Hasil Pemeriksaan Awal Dataset

Berdasarkan pemeriksaan terhadap `data/peminjaman_buku_clean.csv`, diperoleh hasil berikut:

| Jenis Anggota | Jumlah Data | Jumlah Terlambat | Persentase Terlambat |
| ------------- | ----------: | ---------------: | -------------------: |
| Mahasiswa     |         940 |              306 |                32,6% |
| Dosen         |         150 |               34 |                22,7% |
| Staf          |         110 |               34 |                30,9% |
| **Total**     |   **1.200** |          **374** |            **31,2%** |

Tidak ditemukan nilai kosong pada seluruh 10 kolom dataset.

Perbedaan jumlah data dan proporsi keterlambatan menjadi alasan untuk mengevaluasi performa model berdasarkan kelompok anggota.

Hasil pemeriksaan distribusi ini merupakan gambaran karakteristik dataset dan bukan bukti bahwa model mengalami bias.

## 5. Hasil Audit Performa Model

Berdasarkan `origin/main:hasil/tabel_fn_fp_per_jenis.csv`, diperoleh hasil audit berikut:

| Jenis Anggota | Jumlah Data | Aktual Terlambat | Recall |   FPR |  FN |  FP |
| ------------- | ----------: | ---------------: | -----: | ----: | --: | --: |
| Mahasiswa     |         940 |              306 |  0,859 | 0,601 |  43 | 381 |
| Dosen         |         150 |               34 |  0,676 | 0,405 |  11 |  47 |
| Staf          |         110 |               34 |  0,735 | 0,579 |   9 |  44 |

### Interpretasi hasil

1. Mahasiswa memiliki Recall tertinggi sebesar 0,859.
2. Dosen memiliki Recall terendah sebesar 0,676.
3. Staf memiliki Recall sebesar 0,735.
4. FPR tertinggi terdapat pada mahasiswa sebesar 0,601.
5. FPR terendah terdapat pada dosen sebesar 0,405.

Selisih Recall antarkelompok adalah:

0,859 - 0,676 = **0,183**.

Berdasarkan Project Charter:

- Target minimum: selisih Recall maksimal 0,20.
- Target baik: selisih Recall maksimal 0,15.

Dengan demikian, hasil audit memenuhi target minimum, tetapi belum mencapai target baik.

Hasil tersebut menunjukkan adanya perbedaan performa model antarkelompok yang masih perlu diperhatikan.

**Catatan metodologi:** Tabel audit per jenis anggota mencakup 1.200 transaksi berdasarkan hasil prediksi audit yang dihasilkan eksperimen. Angka ini tidak boleh disamakan dengan evaluasi akhir pada 240 data uji yang disajikan dalam `origin/main:hasil/metrik_final.json`.

## 6. Pemeriksaan Berdasarkan Kategori Buku

Selain jenis anggota, performa model juga diperiksa berdasarkan kategori buku melalui `origin/main:hasil/tabel_fn_fp_per_kategori.csv`.

| Kategori Buku | Jumlah Data | Aktual Terlambat | Recall |   FPR |  FN |  FP |
| ------------- | ----------: | ---------------: | -----: | ----: | --: | --: |
| Teks          |         619 |              210 |  0,876 | 0,621 |  26 | 254 |
| Referensi     |         256 |               77 |  0,727 | 0,508 |  21 |  91 |
| Fiksi         |         210 |               51 |  0,843 | 0,472 |   8 |  75 |
| Jurnal        |         115 |               36 |  0,778 | 0,658 |   8 |  52 |

### Interpretasi hasil

1. Kategori teks memiliki Recall tertinggi sebesar 0,876.
2. Kategori referensi memiliki Recall terendah sebesar 0,727.
3. Kategori jurnal memiliki FPR tertinggi sebesar 0,658.
4. Kategori fiksi memiliki FPR sebesar 0,472.

Hasil ini menunjukkan bahwa performa model berbeda pada setiap kategori buku. Perbedaan tersebut perlu diperhatikan dalam evaluasi lanjutan.

## 7. Audit Penggunaan Fitur Jarak

Pengujian tambahan dilakukan dengan membandingkan model yang menggunakan fitur `jarak_km` dan model tanpa fitur tersebut.

| Kondisi           | CV F1 | CV Recall | F1 Uji | Recall Uji | Precision Uji | FPR Uji |
| ----------------- | ----: | --------: | -----: | ---------: | ------------: | ------: |
| Dengan `jarak_km` | 0,534 |     0,625 |  0,556 |      0,827 |         0,419 |   0,521 |
| Tanpa `jarak_km`  | 0,511 |     0,609 |  0,546 |      0,707 |         0,445 |   0,400 |

Penggunaan fitur `jarak_km` meningkatkan Recall dan F1-score pada data uji, tetapi juga meningkatkan FPR dan menurunkan Precision.

Jarak dapat berkaitan dengan kondisi geografis dan sosial ekonomi anggota. Oleh karena itu, penggunaan fitur ini perlu dievaluasi secara hati-hati. Hasil eksperimen belum cukup untuk menyimpulkan bahwa fitur tersebut sepenuhnya adil atau bebas dari dampak diskriminatif.

## 8. Kesimpulan dan Rekomendasi

Berdasarkan hasil audit:

1. Selisih Recall antarkelompok jenis anggota sebesar 0,183. Nilai ini memenuhi target minimum Project Charter sebesar 0,20, tetapi belum mencapai target baik sebesar 0,15.
2. Kelompok dosen memiliki Recall terendah, yaitu 0,676.
3. Kategori referensi memiliki Recall terendah, yaitu 0,727.
4. Fitur `jarak_km` meningkatkan Recall, tetapi juga meningkatkan False Positive Rate.
5. Perbedaan performa antarkelompok perlu dipantau dan dievaluasi secara berkala.

Hasil prediksi hanya boleh digunakan sebagai alat bantu pemberian pengingat awal. Prediksi tidak boleh menjadi dasar otomatis untuk pemberian denda, pemblokiran keanggotaan, atau penilaian kedisiplinan anggota.

**Catatan metodologi:** Audit berdasarkan jenis anggota dan kategori buku menggunakan 1.200 transaksi dengan prediksi out-of-fold (OOF). Hasil tersebut berbeda cakupan dengan evaluasi akhir pada 240 data uji dan tidak boleh disamakan.

