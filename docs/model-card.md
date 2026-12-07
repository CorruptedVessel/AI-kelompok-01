# Model Card

## Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan

### 1. Informasi Model

| Informasi                    | Keterangan                                                                                |
| ---------------------------- | ----------------------------------------------------------------------------------------- |
| Nama Model                   | Model Prediksi Keterlambatan Pengembalian Buku                                            |
| Proyek                       | Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan Menggunakan Machine Learning |
| Versi                        | 1.0 (rancangan)                                                                           |
| Pengembang                   | Kelompok 1                                                                                |
| Penanggung Jawab QA & Ethics | Salwa Rachelia                                                                            |
| Status                       | Dalam Pengembangan                                                                        |

### 2. Tujuan Penggunaan

Model dikembangkan untuk memprediksi kemungkinan keterlambatan pengembalian buku perpustakaan berdasarkan karakteristik peminjaman dan riwayat anggota.

Hasil prediksi digunakan sebagai dasar pemberian pengingat awal agar anggota dapat mengembalikan buku tepat waktu.

### 3. Data yang Digunakan

Model menggunakan dataset sintetis yang dirancang untuk menggambarkan transaksi peminjaman buku perpustakaan.

Dataset direncanakan berisi sekitar 1.200 transaksi dengan proporsi keterlambatan sekitar 31%.

Beberapa fitur yang digunakan antara lain:

- `jenis_anggota`
- `kategori_buku`
- `jumlah_buku`
- `batas_hari`
- `riwayat_pinjam`
- `riwayat_telat`
- `akhir_semester`
- `jarak_km`

Kolom `id_anggota` digunakan sebagai identitas anggota yang telah dipseudonimkan dan tidak digunakan sebagai fitur prediksi.

### 4. Metode dan Algoritma

Proyek membandingkan empat pendekatan machine learning:

1. Baseline
2. Logistic Regression
3. Random Forest
4. Multi-Layer Perceptron (MLP)

Pengolahan data menggunakan pipeline yang mencakup OneHotEncoder untuk fitur kategorikal dan StandardScaler untuk fitur numerik. Evaluasi model direncanakan menggunakan 5-fold Cross Validation.

### 5. Evaluasi Performa

Target evaluasi berdasarkan Project Charter:

| Metrik                       | Target Minimum |   Target Baik |
| ---------------------------- | -------------: | ------------: |
| F1-score                     |           0,50 |          0,55 |
| Recall kelas terlambat       |           0,65 |          0,70 |
| Selisih Recall antarkelompok |  Maksimal 0,20 | Maksimal 0,15 |

Hasil evaluasi model final akan ditambahkan setelah proses pelatihan dan pengujian selesai.

### 6. Pengujian Fairness

Model akan diperiksa berdasarkan tiga jenis anggota:

- Mahasiswa
- Dosen
- Staf

Pemeriksaan dilakukan dengan membandingkan Recall, False Positive Rate (FPR), False Negative (FN), dan False Positive (FP) pada setiap kelompok.

Fitur `jarak_km` juga akan diperiksa untuk mengetahui kemungkinan pengaruhnya terhadap keadilan prediksi.

### 7. Keterbatasan Model

Model memiliki beberapa keterbatasan:

- Dataset yang digunakan merupakan data sintetis sehingga belum tentu menggambarkan seluruh kondisi peminjaman nyata.
- Prediksi merupakan perkiraan berdasarkan pola data, bukan kepastian bahwa anggota akan terlambat.
- Performa model dapat berubah jika karakteristik data aktual berbeda dari data pelatihan.
- Hasil prediksi perlu dievaluasi secara berkala.

### 8. Pertimbangan Etika

Penggunaan model harus memperhatikan prinsip berikut:

1. Hasil prediksi hanya digunakan untuk memberikan pengingat awal.
2. Prediksi tidak boleh digunakan sebagai dasar pemberian denda atau pemblokiran keanggotaan.
3. Identitas anggota harus tetap dilindungi.
4. Performa model perlu diperiksa pada setiap jenis anggota.
5. Penggunaan fitur yang berpotensi menjadi indikator kondisi sosial ekonomi, seperti `jarak_km`, harus dievaluasi.

### 9. Status Dokumen

Dokumen ini masih berupa rancangan. Informasi mengenai algoritma final, hasil evaluasi, dan hasil audit fairness akan diperbarui setelah seluruh proses pengembangan dan pengujian selesai.
