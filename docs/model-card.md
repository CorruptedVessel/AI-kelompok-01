# Model Card

## Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan

### 1. Informasi Model

| Informasi | Keterangan |
|---|---|
| Nama Model | Model Prediksi Keterlambatan Pengembalian Buku |
| Proyek | Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan Menggunakan Machine Learning |
| Versi | 1.0 (final) |
| Pengembang | Kelompok 1 |
| Model Engineer | Jefri Badriyanto Saputra dan Arif Fadillah |
| Penanggung Jawab QA & Ethics | Salwa Rachelia |
| Algoritma | Logistic Regression (class weight seimbang) dalam Pipeline dengan ColumnTransformer |
| Berkas model | `app/model_terlambat.joblib` (berisi pipeline dan threshold) |
| Threshold keputusan | 0,411 |
| Status | Final, telah dievaluasi pada data uji |

### 2. Tujuan Penggunaan

Model memperkirakan kemungkinan keterlambatan pengembalian buku perpustakaan berdasarkan karakteristik transaksi peminjaman dan riwayat anggota.

Hasil prediksi digunakan sebagai dasar pemberian pengingat awal oleh petugas sirkulasi, agar anggota yang berisiko terlambat dapat diingatkan sebelum batas pengembalian.

Prediksi merupakan perkiraan dan tidak dapat memastikan bahwa anggota akan terlambat.

### 3. Data yang Digunakan

Model menggunakan dataset sintetis yang dirancang untuk menggambarkan transaksi peminjaman buku perpustakaan.

Berdasarkan `data/peminjaman_buku_clean.csv`:

- Jumlah data: 1.200 transaksi.
- Jumlah transaksi terlambat: 374 (31,17%).
- Jumlah transaksi tidak terlambat: 826 (68,83%).
- Jumlah kolom: 10.
- Nilai kosong: tidak ditemukan.
- Pembagian data: 80% data latih (960 transaksi) dan 20% data uji (240 transaksi), stratified berdasarkan label.
- Transaksi tanpa riwayat peminjaman (`riwayat_pinjam = 0`): 36 transaksi (3%).

Fitur yang digunakan:

- `jenis_anggota`
- `kategori_buku`
- `jumlah_buku`
- `batas_hari`
- `riwayat_pinjam`
- `riwayat_telat`
- `akhir_semester`
- `jarak_km`
- `rasio_telat` (fitur turunan: `riwayat_telat / riwayat_pinjam`, dihitung di dalam pipeline; bernilai 0,0 bila `riwayat_pinjam = 0`)

Kolom `id_anggota` dipseudonimkan dan **tidak digunakan sebagai fitur**. Pada data sintetis ini pseudonimisasi memakai hash SHA-256 dengan awalan tetap; untuk data perpustakaan sebenarnya diperlukan salt rahasia yang disimpan di luar repository.

### 4. Metode dan Algoritma

Empat pendekatan dibandingkan dengan Stratified 5-fold Cross Validation pada data latih: Baseline (DummyClassifier), Logistic Regression, Random Forest, dan MLP.

Pengolahan fitur:

- OneHotEncoder (`handle_unknown='ignore'`) untuk fitur kategorikal dan StandardScaler untuk fitur numerik.
- Seluruh pengolahan berada di dalam `ColumnTransformer` dan `Pipeline`, sehingga di-fit ulang hanya pada bagian latih di setiap fold dan tidak terjadi kebocoran data.

Model final adalah **Logistic Regression dengan class weight seimbang**. Perbaikan yang diterapkan: fitur `rasio_telat`, class weight, GridSearchCV, dan pemilihan threshold dari `cross_val_predict` pada data latih. Threshold 0,411 dipilih dengan syarat recall minimal 0,72 dan F1 tertinggi; data uji tidak digunakan untuk memilih threshold.

Perbandingan model (5-fold CV, data latih):

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Baseline | 0,689 | 0,000 | 0,000 | 0,000 |
| Logistic Regression | 0,647 | 0,452 | 0,622 | 0,523 |
| Random Forest | 0,631 | 0,429 | 0,545 | 0,480 |
| MLP | 0,722 | 0,598 | 0,341 | 0,433 |

Baseline dan MLP memiliki accuracy tinggi, tetapi recall-nya sangat rendah. Karena itu accuracy tidak dipakai sebagai metrik utama.

### 5. Evaluasi Performa

Target evaluasi berdasarkan Project Charter dan hasil pada data uji (240 transaksi, dipakai satu kali):

| Metrik | Target Minimum | Target Baik | Hasil | Tingkat |
|---|---:|---:|---:|---|
| F1-score kelas terlambat | 0,50 | 0,55 | 0,556 | Baik |
| Recall kelas terlambat | 0,65 | 0,70 | 0,827 | Sangat baik (target 0,75) |
| Selisih Recall antarkelompok | Maksimal 0,20 | Maksimal 0,15 | 0,183 | Minimum |

Hasil lengkap pada data uji:

| Metrik | Nilai |
|---|---:|
| Precision | 0,419 |
| Recall | 0,827 |
| F1-score | 0,556 |
| Accuracy | 0,588 |
| ROC-AUC | 0,721 |
| TP / FN / FP / TN | 62 / 13 / 86 / 79 |

Perkembangan hasil pada data uji setiap tahap perbaikan:

| Tahap | Recall | F1-score |
|---|---:|---:|
| Tanpa class weight (threshold 0,50) | 0,280 | 0,408 |
| + class weight | 0,600 | 0,545 |
| + `rasio_telat` | 0,627 | 0,553 |
| + GridSearchCV | 0,573 | 0,515 |
| + threshold 0,411 | 0,827 | 0,556 |

Class weight dan pemilihan threshold memberi peningkatan terbesar, sedangkan `rasio_telat` dan GridSearchCV hampir tidak menambah. Hasil pada data uji dipakai untuk pelaporan, bukan untuk memilih model atau threshold.

**Konsekuensi beban kerja:** pada threshold 0,411, 148 dari 240 transaksi uji (61,7%) menerima pengingat. Sebanyak 62 di antaranya tepat sasaran dan 86 merupakan pengingat yang sebenarnya tidak diperlukan (precision 0,419). Ini adalah harga dari recall yang tinggi; biayanya rendah karena tindakan yang dipicu hanya berupa pengingat.

### 6. Pengujian Fairness

Audit dilakukan pada prediksi out-of-fold untuk seluruh 1.200 transaksi dengan threshold 0,411:

| Jenis Anggota | Jumlah | Recall | FPR | FN | FP |
|---|---:|---:|---:|---:|---:|
| Mahasiswa | 940 | 0,859 | 0,601 | 43 | 381 |
| Dosen | 150 | 0,676 | 0,405 | 11 | 47 |
| Staf | 110 | 0,735 | 0,579 | 9 | 44 |

- Selisih Recall antarkelompok adalah **0,183**: memenuhi target minimum (0,20), tetapi belum mencapai target baik (0,15).
- Selisih FPR adalah 0,196. Mahasiswa dan staf lebih sering menerima pengingat yang tidak diperlukan dibandingkan dosen.
- Keterlambatan dosen paling sering terlewat (recall terendah, 0,676).
- Dosen dan staf masing-masing hanya memiliki 34 transaksi terlambat, sehingga satu kasus mengubah recall sekitar 0,03. Angka kedua kelompok ini tidak stabil.

Pengujian fitur `jarak_km` pada data uji:

| Kondisi | Precision | Recall | F1-score | FPR |
|---|---:|---:|---:|---:|
| Dengan `jarak_km` | 0,419 | 0,827 | 0,556 | 0,521 |
| Tanpa `jarak_km` | 0,445 | 0,707 | 0,546 | 0,400 |

Tanpa `jarak_km`, target F1 (0,50) dan recall (0,70) tetap terpenuhi, dan FPR menurun. Fitur ini berpotensi menjadi indikator tidak langsung kondisi sosial ekonomi sehingga dapat dihapus tanpa melanggar target, dengan konsekuensi recall turun dari 0,827 menjadi 0,707. Model final yang disimpan tetap memakai `jarak_km`.

### 7. Keterbatasan Model

- Dataset merupakan data sintetis sehingga belum tentu menggambarkan kondisi peminjaman yang sebenarnya.
- Prediksi merupakan perkiraan berdasarkan pola data, bukan kepastian bahwa anggota akan terlambat.
- Precision rendah (0,419): sebagian besar pengingat yang dikirim sebenarnya tidak diperlukan.
- Distribusi data antarjenis anggota tidak seimbang; hasil untuk dosen dan staf tidak stabil karena jumlah sampel kecil.
- Prediksi untuk anggota baru kurang andal: dari 36 transaksi tanpa riwayat (9 terlambat), model hanya menangkap 3 (recall 0,333, FPR 0,370).
- Selisih Recall antarkelompok (0,183) belum mencapai target baik (0,15).
- Model yang disimpan untuk aplikasi dilatih ulang pada seluruh data setelah evaluasi, sehingga angka data uji berlaku untuk model yang dilatih pada data latih saja.
- Performa model dapat berubah jika karakteristik data aktual berbeda dari data pelatihan dan perlu dievaluasi berkala.

### 8. Pertimbangan Etika

1. Hasil prediksi hanya digunakan untuk memberikan pengingat awal.
2. Prediksi **tidak boleh** digunakan sebagai dasar pemberian denda, pemblokiran keanggotaan, atau penilaian kedisiplinan otomatis.
3. Identitas anggota harus tetap dilindungi melalui pseudonimisasi, dan data asli tidak diunggah.
4. Performa model diperiksa pada setiap jenis anggota; ketimpangan FPR berarti sebagian kelompok lebih sering menerima pengingat yang tidak diperlukan.
5. Fitur `jarak_km` berpotensi menjadi indikator tidak langsung kondisi sosial ekonomi dan telah diuji dengan dan tanpa fitur tersebut.
6. Hasil prediksi tetap memerlukan pertimbangan petugas perpustakaan dan tidak boleh menjadi satu-satunya dasar tindakan.
7. Untuk anggota baru, aplikasi menampilkan peringatan bahwa prediksi kurang pasti.

### 9. Status Implementasi dan Dokumen

- Model final tersimpan di `app/model_terlambat.joblib` dan terintegrasi dengan aplikasi Flask (`/predict`, `/riwayat`, form petugas).
- Hasil evaluasi tersimpan di `hasil/metrik_final.json` dan menjadi satu-satunya sumber angka laporan.
- Enam skenario pengujian aplikasi telah dijalankan dengan model final (lihat `docs/skenario-pengujian.md`).
- Audit fairness per jenis anggota dan pengujian `jarak_km` tersedia (lihat `docs/audit-fairness.md`).
- Dokumentasi kode dan data tersedia di README setiap folder.
