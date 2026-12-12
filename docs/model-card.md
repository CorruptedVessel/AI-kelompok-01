# Model Card

## Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan

### 1. Informasi Model

| Informasi | Keterangan |
|---|---|
| Nama Model | Model Prediksi Keterlambatan Pengembalian Buku |
| Proyek | Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan Menggunakan Machine Learning |
| Versi | 1.0 (rancangan) |
| Pengembang | Kelompok 1 |
| Penanggung Jawab QA & Ethics | Salwa Rachelia |
| Status | Dalam Pengembangan |

### 2. Tujuan Penggunaan

Model dikembangkan untuk memperkirakan kemungkinan keterlambatan pengembalian buku perpustakaan berdasarkan karakteristik transaksi peminjaman dan riwayat anggota.

Hasil prediksi direncanakan digunakan sebagai dasar pemberian pengingat awal agar anggota dapat mengembalikan buku tepat waktu.

Prediksi merupakan perkiraan dan tidak dapat memastikan bahwa anggota akan terlambat.

### 3. Data yang Digunakan

Model menggunakan dataset sintetis yang dirancang untuk menggambarkan transaksi peminjaman buku perpustakaan.

Berdasarkan pemeriksaan dataset `data/peminjaman_buku_clean.csv`, diperoleh:

- Jumlah data: 1.200 transaksi.
- Jumlah transaksi terlambat: 374 (31,17%).
- Jumlah transaksi tidak terlambat: 826 (68,83%).
- Jumlah kolom: 10.
- Nilai kosong: tidak ditemukan.

Fitur yang direncanakan untuk pemodelan antara lain:

- `jenis_anggota`
- `kategori_buku`
- `jumlah_buku`
- `batas_hari`
- `riwayat_pinjam`
- `riwayat_telat`
- `akhir_semester`
- `jarak_km`

Kolom `id_anggota` merupakan identitas anggota yang harus dipseudonimkan dan tidak digunakan sebagai fitur prediksi.

### 4. Metode dan Algoritma

Kode awal pada `src/buat_dataset.py` telah mendefinisikan empat pendekatan:

1. Baseline menggunakan DummyClassifier.
2. Logistic Regression.
3. Random Forest.
4. Multi-Layer Perceptron (MLP).

Pengolahan fitur dalam kode awal menggunakan:

- OneHotEncoder untuk fitur kategorikal.
- StandardScaler untuk fitur numerik.
- Pipeline dan ColumnTransformer untuk menggabungkan proses pengolahan fitur dengan model.
- Stratified 5-fold Cross Validation untuk evaluasi awal.

Algoritma tersebut masih merupakan kandidat model. Model final belum dapat ditetapkan berdasarkan pemeriksaan kode yang tersedia.

### 5. Evaluasi Performa

Target evaluasi berdasarkan Project Charter:

| Metrik | Target Minimum | Target Baik |
|---|---:|---:|
| F1-score kelas terlambat | 0,50 | 0,55 |
| Recall kelas terlambat | 0,65 | 0,70 |
| Selisih Recall antarkelompok | Maksimal 0,20 | Maksimal 0,15 |

Hasil evaluasi model final belum tersedia pada implementasi yang diperiksa. Nilai performa akan ditambahkan setelah pelatihan, pemilihan model, dan pengujian pada data uji selesai.

### 6. Pengujian Fairness

Model direncanakan untuk diperiksa berdasarkan tiga jenis anggota:

- Mahasiswa
- Dosen
- Staf

Pemeriksaan dilakukan dengan membandingkan:

- Recall pada setiap kelompok.
- False Positive Rate (FPR).
- False Negative (FN).
- False Positive (FP).

Fitur `jarak_km` juga perlu diuji untuk mengetahui kemungkinan pengaruhnya terhadap performa dan kesetaraan hasil prediksi.

Hasil audit fairness belum tersedia sehingga belum dapat disimpulkan apakah model telah memenuhi target keadilan.

### 7. Keterbatasan Model

Model memiliki beberapa keterbatasan:

- Dataset merupakan data sintetis sehingga belum tentu menggambarkan seluruh kondisi peminjaman buku yang sebenarnya.
- Prediksi merupakan perkiraan berdasarkan pola data, bukan kepastian bahwa anggota akan terlambat.
- Performa model dapat berubah jika karakteristik data aktual berbeda dari data pelatihan.
- Distribusi data antarjenis anggota tidak seimbang.
- Hasil prediksi perlu dievaluasi secara berkala.
- Model final belum terintegrasi dengan aplikasi Flask berdasarkan kode yang diperiksa.

### 8. Pertimbangan Etika

Penggunaan sistem harus memperhatikan prinsip berikut:

1. Hasil prediksi hanya digunakan untuk memberikan pengingat awal.
2. Prediksi tidak boleh digunakan sebagai dasar pemberian denda, pemblokiran keanggotaan, atau penilaian kedisiplinan otomatis.
3. Identitas anggota harus tetap dilindungi melalui pseudonimisasi.
4. Performa model perlu diperiksa pada setiap jenis anggota.
5. Fitur yang berpotensi menjadi indikator tidak langsung kondisi sosial ekonomi, seperti `jarak_km`, harus dievaluasi.
6. Hasil prediksi tetap memerlukan pertimbangan petugas perpustakaan dan tidak boleh menjadi satu-satunya dasar tindakan.

### 9. Status Implementasi dan Dokumen

Berdasarkan pemeriksaan repository:

- Kode awal telah mendefinisikan empat kandidat algoritma.
- Eksplorasi dataset telah dilakukan.
- Audit fairness per jenis anggota belum selesai.
- Model final belum terintegrasi dengan aplikasi Flask.
- Aplikasi Flask yang diperiksa masih menggunakan fungsi `model_tiruan`, sehingga hasil pengujian API belum mencerminkan performa model machine learning final.

Dokumen ini merupakan model card dalam tahap pengembangan. Informasi mengenai model terpilih, hasil evaluasi, dan hasil audit fairness perlu diperbarui setelah seluruh proses pengembangan dan pengujian selesai.