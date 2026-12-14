# Audit Fairness Model

## 1. Tujuan Audit

Audit fairness dilakukan untuk mengetahui apakah model prediksi keterlambatan pengembalian buku memberikan hasil yang adil bagi setiap jenis anggota perpustakaan.

Pengujian dilakukan dengan membandingkan performa model pada tiga kelompok anggota, yaitu mahasiswa, dosen, dan staf.

## 2. Kelompok yang Diaudit

| No. | Jenis Anggota | Jumlah Data |
| --- | ------------- | ----------: |
| 1   | Mahasiswa     |         940 |
| 2   | Dosen         |         150 |
| 3   | Staf          |         110 |
|     | **Total**     |   **1.200** |

## 3. Indikator Audit

- **Recall:** kemampuan model mengenali transaksi yang benar-benar terlambat.
- **False Positive Rate (FPR):** proporsi transaksi yang sebenarnya tepat waktu, tetapi diprediksi terlambat.
- **False Negative (FN):** transaksi yang sebenarnya terlambat, tetapi diprediksi tidak terlambat (pengingat tidak terkirim).
- **False Positive (FP):** transaksi yang sebenarnya tepat waktu, tetapi diprediksi terlambat (pengingat yang tidak diperlukan).
- **Persentase diberi pengingat:** proporsi transaksi kelompok tersebut yang diprediksi terlambat.

## 4. Hasil Pemeriksaan Distribusi Dataset

Berdasarkan `data/peminjaman_buku_clean.csv`:

| Jenis Anggota | Jumlah Data | Jumlah Terlambat | Persentase Terlambat |
| ------------- | ----------: | ---------------: | -------------------: |
| Mahasiswa     |         940 |              306 |                32,6% |
| Dosen         |         150 |               34 |                22,7% |
| Staf          |         110 |               34 |                30,9% |
| **Total**     |   **1.200** |          **374** |            **31,2%** |

Jumlah data mahasiswa jauh lebih banyak dibandingkan dosen dan staf, dan persentase keterlambatan berbeda pada setiap kelompok. Tidak ditemukan nilai kosong pada seluruh 10 kolom dataset.

**Catatan:** bagian ini adalah analisis distribusi data, bukan hasil pengukuran fairness model.

## 5. Metode Audit

- Model: Logistic Regression dengan class weight seimbang dan fitur `rasio_telat`, threshold **0,411** (dipilih dari data latih).
- Prediksi: out-of-fold untuk seluruh 1.200 transaksi, sehingga setiap transaksi diprediksi oleh model yang tidak pernah melihatnya saat pelatihan. Pendekatan ini dipilih agar kelompok kecil (dosen dan staf) memiliki cukup sampel.
- Sumber angka: `hasil/metrik_final.json`, `hasil/tabel_fn_fp_per_jenis.csv`, dan `hasil/tabel_fn_fp_per_kategori.csv`.

## 6. Tabel Hasil Audit Performa Model

| Jenis Anggota | Jumlah | Terlambat | Recall |   FPR |  FN |  FP | Diberi Pengingat |
| ------------- | -----: | --------: | -----: | ----: | --: | --: | ---------------: |
| Mahasiswa     |    940 |       306 |  0,859 | 0,601 |  43 | 381 |            68,5% |
| Dosen         |    150 |        34 |  0,676 | 0,405 |  11 |  47 |            46,7% |
| Staf          |    110 |        34 |  0,735 | 0,579 |   9 |  44 |            62,7% |
| **Seluruh**   |  1.200 |       374 |  0,832 | 0,571 |  63 | 472 |            65,3% |

## 7. Penilaian terhadap Target Keadilan

| Ukuran | Hasil | Target Minimum | Target Baik | Penilaian |
|---|---:|---:|---:|---|
| Selisih Recall antarkelompok | 0,183 | maksimal 0,20 | maksimal 0,15 | Memenuhi minimum, belum mencapai target baik |
| Selisih FPR antarkelompok | 0,196 | maksimal 0,20 (kesepakatan kelompok) | - | Memenuhi, dengan selisih sangat tipis |

Selisih Recall dihitung dari Recall tertinggi (mahasiswa, 0,859) dikurangi Recall terendah (dosen, 0,676). Panduan proyek tidak menetapkan batas FPR; batas 0,20 adalah kesepakatan kelompok.

Temuan:

- **Dosen** paling sering terlewat: Recall terendah (0,676), sehingga sekitar sepertiga keterlambatan dosen tidak diingatkan.
- **Mahasiswa** paling sering menerima pengingat yang tidak diperlukan: FPR 0,601 dan 68,5% transaksi mahasiswa diberi pengingat.
- **Staf** berada di tengah untuk Recall (0,735) tetapi FPR tinggi (0,579).
- Dosen dan staf masing-masing hanya memiliki 34 transaksi terlambat, sehingga satu kasus mengubah Recall sekitar 0,03. Perbedaan antar-kelompok pada dosen dan staf tidak dapat disimpulkan secara kuat.

## 8. Hasil per Kategori Buku

| Kategori Buku | Jumlah | Terlambat | Recall |   FPR |
| ------------- | -----: | --------: | -----: | ----: |
| Teks          |    619 |       210 |  0,876 | 0,621 |
| Referensi     |    256 |        77 |  0,727 | 0,508 |
| Fiksi         |    210 |        51 |  0,843 | 0,472 |
| Jurnal        |    115 |        36 |  0,778 | 0,658 |

Keterlambatan buku teks paling baik tertangkap (Recall 0,876), sedangkan referensi paling sering terlewat (0,727). FPR tertinggi pada jurnal (0,658) dan terendah pada fiksi (0,472).

## 9. Pemeriksaan Fitur Jarak

Fitur `jarak_km` diperiksa karena jarak tempat tinggal ke perpustakaan berpotensi menjadi indikator tidak langsung kondisi sosial ekonomi anggota. Model dibandingkan dengan dan tanpa fitur tersebut pada data uji (240 transaksi):

| Kondisi | Precision | Recall | F1-score |   FPR |
| ------- | --------: | -----: | -------: | ----: |
| Dengan `jarak_km` | 0,419 | 0,827 | 0,556 | 0,521 |
| Tanpa `jarak_km`  | 0,445 | 0,707 | 0,546 | 0,400 |

Tanpa `jarak_km`, F1-score (0,546) dan Recall (0,707) tetap memenuhi target (F1 ≥ 0,50 dan Recall ≥ 0,70), serta FPR turun. Artinya fitur ini dapat dihapus tanpa melanggar target, dengan konsekuensi Recall turun dari 0,827 menjadi 0,707. Model final yang tersimpan masih memakai `jarak_km`; keputusan penghapusan dapat diambil bila kelompok memprioritaskan perlindungan privasi sosial ekonomi.

## 10. Kinerja pada Anggota Baru

| Kelompok | Jumlah | Terlambat | Prediksi Terlambat | Recall |   FPR |
| -------- | -----: | --------: | -----------------: | -----: | ----: |
| Anggota baru (`riwayat_pinjam = 0`) | 36 | 9 | 13 | 0,333 | 0,370 |

Model hanya menangkap 3 dari 9 keterlambatan anggota baru. Jumlah sampel sangat kecil sehingga angka ini hanya indikatif. Aplikasi menampilkan peringatan bahwa prediksi untuk anggota baru kurang pasti, dan petugas disarankan memakai pertimbangan sendiri.

## 11. Kesimpulan Audit

Model memenuhi target minimum keadilan: selisih Recall antarkelompok 0,183 (batas 0,20) dan selisih FPR 0,196 (batas kesepakatan 0,20). Target baik (selisih Recall maksimal 0,15) belum tercapai.

Ketidakadilan yang paling nyata adalah beban pengingat yang tidak diperlukan: mahasiswa dan staf lebih sering menerima pengingat yang sebenarnya tidak perlu dibandingkan dosen, sedangkan keterlambatan dosen lebih sering terlewat.

Keterbatasan audit: data sintetis, kelompok dosen dan staf kecil, dan angka anggota baru berbasis 36 transaksi. Usulan perbaikan: mengumpulkan lebih banyak data dosen dan staf, mengevaluasi ulang pada data perpustakaan sebenarnya, dan mempertimbangkan penghapusan `jarak_km`.

Prediksi model hanya digunakan sebagai dasar pemberian pengingat awal, bukan untuk memberikan denda, memblokir keanggotaan, atau menilai kedisiplinan anggota.
