# Audit Fairness Model

## 1. Tujuan Audit

Audit fairness dilakukan untuk mengetahui apakah model prediksi keterlambatan pengembalian buku memberikan hasil yang adil bagi setiap jenis anggota perpustakaan.

Pengujian direncanakan dengan membandingkan performa model pada tiga kelompok anggota, yaitu mahasiswa, dosen, dan staf.

## 2. Kelompok yang Diaudit

| No. | Jenis Anggota | Jumlah Data |
| --- | ------------- | ----------: |
| 1   | Mahasiswa     |         940 |
| 2   | Dosen         |         150 |
| 3   | Staf          |         110 |
|     | **Total**     |   **1.200** |

## 3. Indikator Audit

Audit menggunakan indikator berikut:

- **Recall:** Mengukur kemampuan model mengenali transaksi yang benar-benar terlambat.
- **False Positive Rate (FPR):** Mengukur proporsi transaksi yang sebenarnya tidak terlambat, tetapi diprediksi terlambat.
- **False Negative (FN):** Jumlah transaksi yang sebenarnya terlambat, tetapi diprediksi tidak terlambat.
- **False Positive (FP):** Jumlah transaksi yang sebenarnya tidak terlambat, tetapi diprediksi terlambat.

## 4. Hasil Pemeriksaan Awal Dataset

Berdasarkan pemeriksaan terhadap `data/peminjaman_buku_clean.csv`, diperoleh hasil berikut:

| Jenis Anggota | Jumlah Data | Jumlah Terlambat | Persentase Terlambat |
| ------------- | ----------: | ---------------: | -------------------: |
| Mahasiswa     |         940 |              306 |                32,6% |
| Dosen         |         150 |               34 |                22,7% |
| Staf          |         110 |               34 |                30,9% |
| **Total**     |   **1.200** |          **374** |            **31,2%** |

Pemeriksaan menunjukkan bahwa jumlah data mahasiswa lebih banyak dibandingkan dosen dan staf. Persentase keterlambatan juga berbeda pada setiap kelompok.

Kondisi tersebut menjadi dasar untuk melakukan evaluasi performa model secara terpisah pada setiap kelompok.

Tidak ditemukan nilai kosong pada seluruh 10 kolom dataset.

**Catatan:** Hasil pada bagian ini merupakan analisis distribusi data, bukan hasil pengukuran fairness model.

## 5. Tabel Hasil Audit Performa Model

Audit performa model belum dapat dihitung karena implementasi model final dan hasil prediksi pada data pengujian belum tersedia pada branch yang diperiksa.

| Jenis Anggota |         Recall |            FPR |             FN |             FP |
| ------------- | -------------: | -------------: | -------------: | -------------: |
| Mahasiswa     | Belum dihitung | Belum dihitung | Belum dihitung | Belum dihitung |
| Dosen         | Belum dihitung | Belum dihitung | Belum dihitung | Belum dihitung |
| Staf          | Belum dihitung | Belum dihitung | Belum dihitung | Belum dihitung |

## 6. Target Pemeriksaan Keadilan

Berdasarkan Project Charter, target pemeriksaan fairness adalah:

- Selisih Recall antarkelompok maksimal 0,20 untuk target minimum.
- Selisih Recall antarkelompok maksimal 0,15 untuk target yang baik.
- Perbedaan FPR antarkelompok juga perlu diperhatikan.

Selisih Recall dihitung dari nilai Recall tertinggi dikurangi nilai Recall terendah di antara kelompok anggota.

## 7. Pemeriksaan Fitur Jarak

Fitur `jarak_km` perlu diperiksa karena jarak tempat tinggal ke perpustakaan berpotensi menjadi indikator tidak langsung kondisi sosial ekonomi anggota.

Pemeriksaan direncanakan melalui perbandingan dua kondisi:

1. Model menggunakan fitur `jarak_km`.
2. Model tanpa menggunakan fitur `jarak_km`.

Perbandingan ini diperlukan untuk mengetahui pengaruh fitur tersebut terhadap performa dan kesetaraan hasil prediksi.

Hasil pengujian belum tersedia sehingga belum dapat disimpulkan apakah fitur `jarak_km` menimbulkan bias.

## 8. Kondisi Implementasi Saat Ini

Berdasarkan pemeriksaan kode pada branch `feat/qa-ethics-salwa`:

- `src/buat_dataset.py` telah mendefinisikan Baseline, Logistic Regression, Random Forest, dan MLP.
- `src/eksplorasi_data.py` telah melakukan eksplorasi distribusi keterlambatan berdasarkan jenis anggota dan kategori buku.
- Evaluasi Recall dan FPR per jenis anggota belum ditemukan.
- Perbandingan model dengan dan tanpa fitur `jarak_km` belum ditemukan.
- Aplikasi Flask masih menggunakan fungsi model tiruan (`model_tiruan`), bukan model ML final.

Dengan demikian, hasil audit fairness model masih berstatus menunggu integrasi model final dan evaluasi pada data pengujian.

## 9. Kesimpulan Audit

Pemeriksaan awal menunjukkan bahwa distribusi data antarjenis anggota belum seimbang. Mahasiswa mendominasi dataset dengan 940 dari 1.200 transaksi.

Perbedaan proporsi keterlambatan antar kelompok perlu diperhatikan dalam evaluasi model. Namun, kondisi tersebut belum cukup untuk menyatakan bahwa model mengalami bias.

Audit lanjutan perlu dilakukan setelah model final tersedia, khususnya melalui pengukuran Recall, FPR, FN, dan FP pada setiap jenis anggota serta pengujian pengaruh fitur `jarak_km`.

Prediksi model hanya digunakan sebagai dasar pemberian pengingat awal, bukan untuk memberikan denda, memblokir keanggotaan, atau menilai kedisiplinan anggota.
