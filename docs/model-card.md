# Model Card

## Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan

### 1. Informasi Model

| Informasi                    | Keterangan                                                                                |
| ---------------------------- | ----------------------------------------------------------------------------------------- |
| Nama Model                   | Model Prediksi Keterlambatan Pengembalian Buku                                            |
| Proyek                       | Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan Menggunakan Machine Learning |
| Versi                        | 1.0 (dokumentasi evaluasi)                                                                |
| Pengembang                   | Kelompok 1                                                                                |
| Penanggung Jawab QA & Ethics | Salwa Rachelia                                                                            |
| Algoritma Final              | Logistic Regression                                                                       |
| Status                       | Model telah dilatih dan dievaluasi; pengujian aplikasi terbaru masih perlu diverifikasi   |

### 2. Tujuan Penggunaan

Model dikembangkan untuk memperkirakan kemungkinan keterlambatan pengembalian buku perpustakaan berdasarkan karakteristik transaksi peminjaman dan riwayat anggota.

Hasil prediksi ditujukan sebagai dasar pemberian pengingat awal agar anggota dapat mengembalikan buku tepat waktu.

Prediksi merupakan perkiraan berdasarkan pola data, bukan kepastian bahwa anggota akan terlambat. Oleh karena itu, hasil prediksi tidak boleh menjadi satu-satunya dasar pengambilan keputusan oleh petugas perpustakaan.

### 3. Data yang Digunakan

Model menggunakan dataset sintetis yang dirancang untuk menggambarkan transaksi peminjaman buku perpustakaan.

Berdasarkan pemeriksaan dataset `data/peminjaman_buku_clean.csv`, diperoleh:

- Jumlah data: 1.200 transaksi.
- Jumlah transaksi terlambat: 374 (31,17%).
- Jumlah transaksi tidak terlambat: 826 (68,83%).
- Jumlah kolom: 10.
- Nilai kosong: tidak ditemukan.

Fitur masukan yang digunakan dalam pemodelan meliputi:

- `jenis_anggota`
- `kategori_buku`
- `jumlah_buku`
- `batas_hari`
- `riwayat_pinjam`
- `riwayat_telat`
- `akhir_semester`
- `jarak_km`

Model juga menggunakan fitur turunan `rasio_telat`, yaitu perbandingan antara jumlah riwayat keterlambatan dan jumlah riwayat peminjaman. Nilainya dihitung melalui proses rekayasa fitur.

Kolom `id_anggota` digunakan untuk identifikasi dan pencatatan riwayat, bukan sebagai fitur prediksi. Identitas anggota tetap perlu dilindungi dan tidak boleh ditampilkan secara terbuka.

### 4. Metode dan Algoritma

Model final yang digunakan adalah **Logistic Regression** dengan parameter `C = 0.01`.

Proses pengembangan model mencakup:

- Pengolahan fitur menggunakan pipeline.
- OneHotEncoder untuk fitur kategorikal.
- StandardScaler untuk fitur numerik.
- ColumnTransformer untuk menggabungkan pengolahan fitur.
- Rekayasa fitur `rasio_telat`.
- Perbandingan model melalui Stratified 5-fold Cross Validation.
- Penentuan threshold berdasarkan prediksi out-of-fold pada data pelatihan.

Threshold yang digunakan pada model final adalah **0,411**.

Model disimpan dalam berkas `app/model_terlambat.joblib` untuk digunakan oleh aplikasi Flask.

### 5. Evaluasi Performa

Evaluasi akhir dilakukan pada 240 data uji yang terpisah dari proses pelatihan.

Hasil evaluasi model final:

| Metrik    | Hasil |
| --------- | ----: |
| Accuracy  | 0,588 |
| Precision | 0,419 |
| Recall    | 0,827 |
| F1-score  | 0,556 |
| ROC-AUC   | 0,721 |
| Threshold | 0,411 |

Hasil confusion matrix pada data uji:

| Komponen            | Jumlah |
| ------------------- | -----: |
| True Positive (TP)  |     62 |
| False Negative (FN) |     13 |
| False Positive (FP) |     86 |
| True Negative (TN)  |     79 |

Berdasarkan Project Charter, target evaluasi adalah:

| Metrik                       | Target Minimum |   Target Baik | Hasil |
| ---------------------------- | -------------: | ------------: | ----- |
| F1-score kelas terlambat     |           0,50 |          0,55 | 0,556 |
| Recall kelas terlambat       |           0,65 |          0,70 | 0,827 |
| Selisih Recall antarkelompok |  Maksimal 0,20 | Maksimal 0,15 | 0,183 |

Model memenuhi target minimum dan target baik untuk F1-score serta Recall. Namun, selisih Recall antarkelompok baru memenuhi target minimum, belum mencapai target baik.

Nilai False Positive yang cukup tinggi menunjukkan bahwa masih terdapat transaksi yang diprediksi terlambat meskipun kenyataannya tidak terlambat. Kondisi ini perlu diperhatikan dalam penggunaan hasil prediksi.

### 6. Pengujian Fairness

Audit fairness dilakukan dengan membandingkan performa model berdasarkan jenis anggota dan kategori buku pada 1.200 data menggunakan prediksi out-of-fold (OOF). Hasil audit ini digunakan untuk melihat perbedaan performa model antarkelompok.

**6.1 Audit berdasarkan jenis anggota**

| Jenis Anggota | Jumlah Data | Recall | FN Rate | FP Rate |
| ------------- | ----------: | -----: | ------: | ------: |
| Dosen         |         150 |  0,676 |   0,324 |   0,405 |
| Mahasiswa     |         940 |  0,859 |   0,141 |   0,601 |
| Staf          |         110 |  0,735 |   0,265 |   0,579 |

Selisih Recall tertinggi dan terendah adalah 0,183. Nilai tersebut masih memenuhi batas minimum Project Charter sebesar 0,20, tetapi belum mencapai target baik sebesar 0,15.

Recall terendah terdapat pada kelompok dosen, sedangkan Recall tertinggi terdapat pada kelompok mahasiswa. Perbedaan ini perlu menjadi perhatian dalam evaluasi lanjutan.

**6.2 Audit berdasarkan kategori buku**

| Kategori Buku | Jumlah Data | Recall | FN Rate | FP Rate |
| ------------- | ----------: | -----: | ------: | ------: |
| Teks          |         619 |  0,876 |   0,124 |   0,621 |
| Referensi     |         256 |  0,727 |   0,273 |   0,508 |
| Fiksi         |         210 |  0,843 |   0,157 |   0,472 |
| Jurnal        |         115 |  0,778 |   0,222 |   0,658 |

Hasil menunjukkan bahwa kategori referensi memiliki Recall terendah, sedangkan kategori teks memiliki Recall tertinggi. Kategori jurnal memiliki FP Rate tertinggi.

**6.3 Evaluasi fitur jarak**

Pengujian tambahan membandingkan performa model dengan dan tanpa fitur `jarak_km`.

| Kondisi           | F1 Uji | Recall Uji | Precision Uji | FPR Uji |
| ----------------- | -----: | ---------: | ------------: | ------: |
| Dengan `jarak_km` |  0,556 |      0,827 |         0,419 |   0,521 |
| Tanpa `jarak_km`  |  0,546 |      0,707 |         0,445 |   0,400 |

Penggunaan fitur `jarak_km` meningkatkan Recall dan F1-score, tetapi menurunkan Precision serta meningkatkan False Positive Rate.

Karena jarak dapat berkaitan dengan kondisi geografis dan sosial ekonomi anggota, penggunaannya perlu dievaluasi secara hati-hati. Hasil eksperimen ini belum cukup untuk menyimpulkan bahwa fitur tersebut sepenuhnya adil atau bebas dari dampak diskriminatif.

Catatan: audit kelompok dan kategori menggunakan 1.200 data, sedangkan evaluasi akhir menggunakan 240 data uji. Kedua hasil tersebut memiliki cakupan evaluasi yang berbeda dan tidak boleh disamakan.

### 7. Keterbatasan Model

Model memiliki beberapa keterbatasan:

- Dataset merupakan data sintetis sehingga belum tentu menggambarkan seluruh kondisi peminjaman buku yang sebenarnya.
- Performa pada data sintetis belum menjamin performa yang sama pada data perpustakaan nyata.
- Precision sebesar 0,419 dan FP yang cukup tinggi menunjukkan bahwa prediksi positif masih perlu diperhatikan.
- Performa model berbeda pada setiap kelompok anggota dan kategori buku.
- Kelompok anggota baru memiliki Recall yang rendah, yaitu 0,333 berdasarkan evaluasi tambahan terhadap 36 anggota baru dengan 9 transaksi aktual terlambat.
- Fitur `jarak_km` memiliki trade-off antara peningkatan Recall dan peningkatan False Positive Rate.
- Hasil prediksi dapat berubah jika karakteristik data aktual berbeda dari data pelatihan.
- Evaluasi dan pemantauan berkala diperlukan sebelum model digunakan pada lingkungan operasional.

### 8. Pertimbangan Etika

Penggunaan sistem harus memperhatikan prinsip berikut:

1. Hasil prediksi hanya digunakan sebagai alat bantu pemberian pengingat awal.
2. Prediksi tidak boleh digunakan sebagai dasar otomatis untuk pemberian denda, pemblokiran keanggotaan, atau penilaian kedisiplinan anggota.
3. Identitas anggota harus dilindungi melalui pembatasan akses dan pseudonimisasi.
4. Performa model perlu diperiksa secara berkala pada setiap jenis anggota dan kategori buku.
5. Fitur yang berpotensi menjadi indikator tidak langsung kondisi sosial ekonomi, seperti `jarak_km`, harus dievaluasi secara hati-hati.
6. Anggota baru perlu mendapatkan perhatian khusus karena hasil evaluasi tambahan menunjukkan Recall yang lebih rendah.
7. Hasil prediksi harus tetap ditinjau oleh petugas perpustakaan dan tidak boleh menjadi satu-satunya dasar tindakan.
8. Penggunaan data anggota harus memperhatikan tujuan pengumpulan data dan perlindungan privasi.

### 9. Status Implementasi dan Dokumen

Berdasarkan pemeriksaan repository:

- Dataset sintetis telah tersedia dan digunakan dalam proses pengembangan model.
- Model final Logistic Regression telah dilatih dan dievaluasi.
- Hasil evaluasi akhir dan audit fairness tersedia pada direktori `hasil/` di `origin/main`.
- Model disimpan dalam `app/model_terlambat.joblib`.
- Implementasi aplikasi pada `origin/main` telah menggunakan fungsi pemuatan dan prediksi model dari `src/fitur.py`.
- Aplikasi Flask menggunakan model untuk menghasilkan prediksi dan menyimpan riwayat prediksi.
- Pengujian langsung terhadap seluruh alur aplikasi versi terbaru masih perlu dilakukan untuk memastikan integrasi dan perilakunya berjalan sesuai harapan.

Dokumen ini merupakan model card yang menjelaskan tujuan, data, metode, performa, fairness, keterbatasan, dan pertimbangan etika model. Hasil evaluasi perlu diperbarui apabila terdapat perubahan dataset, algoritma, parameter, threshold, atau implementasi sistem.
