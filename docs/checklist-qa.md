# Checklist Quality Assurance (QA)

## 1. Tujuan

Checklist QA digunakan untuk memastikan bahwa pengembangan sistem prediksi keterlambatan pengembalian buku telah diperiksa dari aspek repository, eksperimen model, fairness, etika, aplikasi, dan konsistensi dokumentasi.

Status setiap pemeriksaan ditentukan berdasarkan bukti yang tersedia di repository dan hasil pengujian program.

Keterangan:

- [x] Sudah diperiksa dan memiliki bukti.
- [ ] Belum dilakukan atau belum memiliki bukti yang memadai.
- [~] Sudah dilakukan sebagian, tetapi belum memenuhi seluruh kriteria.

## 2. Pemeriksaan Repository

- [x] Struktur folder utama repository tersedia.
- [x] Kode program tersedia di repository.
- [x] Dataset dan dokumentasi data tersedia.
- [x] Notebook eksperimen tersedia di repository.
- [x] Aplikasi Flask tersedia dan dapat dijalankan.
- [x] Dokumentasi model card tersedia.
- [x] Dokumentasi audit fairness tersedia.
- [x] Dokumentasi skenario pengujian API tersedia.
- [x] Kontribusi QA tercatat melalui commit dan pull request.
- [x] Kontribusi Data Engineer tercatat melalui commit dan pull request.

Catatan:

Repository telah memiliki dataset bersih sebanyak 1.200 transaksi, kode eksplorasi dan pelatihan model, notebook eksperimen, aplikasi Flask, artefak model, hasil evaluasi, serta dokumentasi QA dan etika.

## 3. Pemeriksaan Model

- [x] Empat kandidat model telah didefinisikan: Baseline, Logistic Regression, Random Forest, dan MLP.
- [x] Perbandingan model menggunakan Stratified 5-fold Cross Validation telah tersedia.
- [x] Accuracy, Precision, Recall, F1-score, dan ROC-AUC telah dicatat.
- [x] Model terpilih telah ditentukan, yaitu Logistic Regression.
- [x] Parameter model terpilih telah dicatat (C = 0,01).
- [x] Evaluasi menggunakan data uji telah tersedia.
- [x] Confusion matrix model final telah tersedia.
- [x] Threshold model telah ditentukan sebesar 0,411.
- [x] Artefak model final tersedia di `app/model_terlambat.joblib`.
- [ ] Integrasi model Machine Learning final ke aplikasi Flask belum dilakukan.

### Hasil 5-fold Cross Validation

| Model               | Accuracy | Precision | Recall | F1-score | ROC-AUC |
| ------------------- | -------: | --------: | -----: | -------: | ------: |
| Baseline            |    0,689 |     0,000 |  0,000 |    0,000 |   0,500 |
| Logistic Regression |    0,647 |     0,452 |  0,622 |    0,523 |   0,710 |
| Random Forest       |    0,631 |     0,429 |  0,545 |    0,480 |   0,681 |
| MLP                 |    0,722 |     0,598 |  0,341 |    0,433 |   0,702 |

Catatan:

MLP memperoleh Accuracy tertinggi, sedangkan Logistic Regression memperoleh F1-score dan Recall tertinggi. Logistic Regression dipilih sebagai model final dengan mempertimbangkan kebutuhan mendeteksi transaksi yang berpotensi terlambat. Nilai di atas merupakan rata-rata 5-fold Cross Validation.

### Hasil Evaluasi Data Uji Model Final

| Metrik    | Nilai |
| --------- | ----: |
| Threshold | 0,411 |
| Accuracy  | 0,588 |
| Precision | 0,419 |
| Recall    | 0,827 |
| F1-score  | 0,556 |
| ROC-AUC   | 0,721 |
| TP        |    62 |
| FN        |    13 |
| FP        |    86 |
| TN        |    79 |

Catatan:

Model memperoleh Recall sebesar 0,827, tetapi Precision masih sebesar 0,419. Jumlah False Positive yang tinggi menunjukkan perlunya evaluasi lanjutan agar sistem tidak terlalu sering memberikan peringatan kepada anggota yang sebenarnya tidak terlambat.

## 4. Pemeriksaan Fairness dan Etika

- [x] Distribusi data mahasiswa, dosen, dan staf telah diperiksa.
- [x] Recall setiap kelompok berdasarkan hasil prediksi telah tersedia.
- [x] False Positive Rate setiap kelompok telah tersedia.
- [x] False Negative dan False Positive setiap kelompok telah dicatat.
- [x] Selisih Recall antarkelompok telah dihitung.
- [x] Pengaruh fitur `jarak_km` telah diuji.
- [x] `id_anggota` tidak digunakan sebagai fitur prediksi.
- [x] Rekomendasi etika penggunaan prediksi sebagai pengingat awal telah didokumentasikan.
- [~] Evaluasi fairness perlu diverifikasi kembali menggunakan protokol dan pembagian data uji yang konsisten.

### Distribusi Dataset

| Jenis Anggota | Jumlah Data | Terlambat | Persentase |
| ------------- | ----------: | --------: | ---------: |
| Mahasiswa     |         940 |       306 |      32,6% |
| Dosen         |         150 |        34 |      22,7% |
| Staf          |         110 |        34 |      30,9% |
| Total         |       1.200 |       374 |      31,2% |

### Hasil Audit Per Jenis Anggota

| Jenis Anggota | Recall |   FPR |  FN |  FP |
| ------------- | -----: | ----: | --: | --: |
| Mahasiswa     |  0,859 | 0,601 |  43 | 381 |
| Dosen         |  0,676 | 0,405 |  11 |  47 |
| Staf          |  0,735 | 0,579 |   9 |  44 |

Selisih Recall tertinggi dan terendah adalah 0,183. Nilai ini memenuhi target minimum proyek sebesar 0,20, tetapi belum memenuhi target baik sebesar 0,15.

Catatan:

Hasil audit per jenis anggota berasal dari tabel evaluasi kelompok berjumlah 1.200 data. Hasil tersebut perlu dibedakan dari confusion matrix uji akhir yang berjumlah 240 data. Kesimpulan fairness perlu mempertimbangkan perbedaan protokol evaluasi tersebut.

### Hasil Pengujian Fitur Jarak

| Metrik        | Dengan `jarak_km` | Tanpa `jarak_km` |
| ------------- | ----------------: | ---------------: |
| CV F1         |             0,534 |            0,511 |
| CV Recall     |             0,625 |            0,609 |
| Uji F1        |             0,556 |            0,546 |
| Uji Recall    |             0,827 |            0,707 |
| Uji Precision |             0,419 |            0,445 |
| Uji FPR       |             0,521 |            0,400 |

Catatan:

Penggunaan fitur `jarak_km` meningkatkan F1 dan Recall, tetapi juga meningkatkan FPR. Fitur ini berpotensi menjadi proksi kondisi sosial ekonomi sehingga perlu diawasi. Hasil ini belum cukup untuk menyatakan adanya diskriminasi.

### Pengujian Anggota Baru

Berdasarkan `hasil/metrik_final.json`:

- Jumlah anggota baru: 36.
- Recall anggota baru: 0,333.
- FPR anggota baru: 0,370.
- Recall seluruh data pada tabel tersebut: 0,832.

Performa pada anggota baru lebih rendah dibandingkan keseluruhan data. Kondisi ini perlu menjadi perhatian dalam pengembangan berikutnya.

## 5. Pemeriksaan Aplikasi

### Hasil Pengujian API

Pengujian dilakukan menggunakan aplikasi Flask yang dijalankan secara lokal pada `http://127.0.0.1:5000`. Pengujian menggunakan enam skenario yang tersedia pada `app/test_api.py`.

| No. | Skenario | HTTP Status | Hasil |
|---|---|---:|---|
| 1 | Anggota berisiko | 200 | Terlambat |
| 2 | Anggota tepat waktu | 200 | Tidak terlambat |
| 3 | Anggota baru | 200 | Terlambat |
| 4a | Jumlah buku negatif | 400 | Input ditolak |
| 4b | Jenis anggota kosong | 400 | Input ditolak |
| 5 | Kategori buku baru | 200 | Prediksi disertai peringatan |

Catatan:

Seluruh enam skenario berhasil memberikan respons sesuai perilaku yang diprogramkan. Empat skenario menghasilkan respons HTTP 200 dan dua skenario validasi menghasilkan HTTP 400.

Namun, pengujian tersebut masih menggunakan fungsi `model_tiruan()` dan belum membuktikan penggunaan artefak Machine Learning final.

### Pengujian Penyimpanan Riwayat

- [x] Endpoint `/riwayat` dapat diakses.
- [x] Empat prediksi valid berhasil disimpan ke database.
- [x] Data riwayat berhasil ditampilkan dalam format JSON.
- [x] Data ditampilkan berdasarkan urutan ID terbaru.
- [x] Kategori buku yang tidak dikenal tetap diberi penanda.

Hasil pemeriksaan endpoint `/riwayat` menunjukkan empat data berhasil tersimpan dan ditampilkan. Dua permintaan dengan input tidak valid tidak menghasilkan data riwayat baru.

### Pemeriksaan Antarmuka Pengguna

- [x] Halaman `/form` berhasil dibuka melalui browser.
- [x] Formulir input anggota dan peminjaman tersedia.
- [~] Tampilan antarmuka masih sederhana dan memerlukan pengembangan.
- [ ] Pengujian interaksi tombol prediksi melalui browser.
- [ ] Pengujian interaksi tombol pengingat melalui browser.

Catatan:

Halaman aplikasi telah berhasil ditampilkan, tetapi desain antarmuka masih menggunakan tata letak formulir sederhana. Perbaikan yang disarankan meliputi pengelompokan formulir, peningkatan tampilan tombol, penyajian hasil prediksi dalam bentuk kartu, dan penambahan tampilan riwayat.

Tombol pengingat pada kode antarmuka masih berupa simulasi menggunakan pesan `alert`, sehingga belum dapat dianggap sebagai fitur pengiriman pengingat yang sebenarnya.

### Status Integrasi Model

- [x] Artefak model final tersedia di `app/model_terlambat.joblib`.
- [x] Metadata model final berhasil diperiksa.
- [ ] Model final digunakan oleh endpoint `/predict`.
- [ ] Pengujian ulang API menggunakan model final.
- [ ] Perbandingan hasil prediksi API dengan prediksi langsung model final.

Catatan:

Berdasarkan pemeriksaan `app/app.py`, endpoint `/predict` masih menggunakan fungsi `model_tiruan(data)`. Model final belum diintegrasikan ke aplikasi Flask. Oleh karena itu, hasil pengujian API hanya membuktikan fungsi aplikasi sementara, bukan performa model Machine Learning final.

### Pemeriksaan Kompatibilitas Dependensi

Hasil pemeriksaan lingkungan pengujian:

| Komponen | Versi |
|---|---|
| Python | 3.14.7 |
| scikit-learn lingkungan | 1.9.1 |
| scikit-learn pada artefak model | 1.10.0 |
| pandas | 3.1.1 |
| numpy | 2.5.4 |
| Flask | 3.1.3 |
| joblib | 1.6.0 |

Catatan:

Artefak model berhasil dimuat setelah direktori `src` ditambahkan ke `PYTHONPATH`. Namun, muncul peringatan ketidaksesuaian versi scikit-learn antara lingkungan pengujian dan versi yang digunakan saat artefak dibuat. Kompatibilitas prediksi masih perlu diverifikasi menggunakan dependensi yang konsisten.

File `requirements.txt` juga belum menetapkan versi spesifik setiap dependensi.

### Kesimpulan Pemeriksaan Aplikasi

Secara teknis, aplikasi Flask dapat dijalankan, menerima permintaan prediksi, melakukan validasi input, menyimpan hasil ke SQLite, dan menampilkan riwayat prediksi. Halaman formulir juga berhasil dibuka melalui browser.

Namun, masih terdapat pekerjaan yang perlu diselesaikan, yaitu integrasi model final, verifikasi kompatibilitas dependensi, pengujian interaksi antarmuka, dan pengembangan fitur pengingat yang saat ini masih berupa simulasi.

## 6. Konsistensi Dokumen

- [x] Dokumentasi model card tersedia.
- [x] Dokumentasi audit fairness tersedia.
- [x] Dokumentasi skenario pengujian API tersedia.
- [x] Hasil evaluasi final tersedia dalam `hasil/metrik_final.json`.
- [x] Tabel Cross Validation tersedia.
- [x] Confusion matrix tersedia.
- [x] Tabel analisis FN dan FP tersedia.
- [x] Tabel pengujian `jarak_km` tersedia.
- [~] Model card perlu diperbarui berdasarkan hasil model final.
- [~] Audit fairness perlu diperbarui berdasarkan hasil evaluasi terbaru.
- [ ] Angka evaluasi pada laporan dan slide perlu dicocokkan.
- [ ] Screenshot dan tabel akhir perlu diverifikasi kembali.
- [ ] Status integrasi model pada seluruh dokumentasi perlu diseragamkan.

## 7. Kesimpulan Pemeriksaan QA

Berdasarkan pemeriksaan repository, evaluasi model, audit fairness, dan pengujian aplikasi, proyek telah memiliki komponen utama untuk sistem prediksi keterlambatan pengembalian buku. Repository menyediakan dataset, kode pemrosesan, beberapa kandidat model, artefak model, hasil evaluasi, serta dokumentasi QA dan etika.

Hasil evaluasi menunjukkan bahwa Logistic Regression dipilih sebagai model final dengan threshold 0,411. Pada data pengujian, model memperoleh accuracy 0,588, precision 0,419, recall 0,827, F1-score 0,556, dan ROC-AUC 0,721. Hasil audit fairness juga menunjukkan adanya perbedaan recall antarkelompok anggota yang perlu menjadi perhatian dalam penggunaan model.

Pengujian aplikasi Flask menunjukkan bahwa endpoint prediksi dapat menerima permintaan, melakukan validasi input, dan menyimpan empat prediksi valid ke database. Endpoint riwayat juga dapat menampilkan data yang tersimpan. Namun, pengujian API masih menggunakan fungsi `model_tiruan()`, sehingga belum membuktikan bahwa model Machine Learning final telah terintegrasi dengan aplikasi.

Beberapa hal yang masih perlu ditindaklanjuti sebelum aplikasi dinyatakan siap digunakan secara penuh adalah:

1. Mengintegrasikan artefak model final ke endpoint `/predict`.
2. Melakukan pengujian ulang API menggunakan model final.
3. Menyamakan versi dependensi dengan lingkungan saat model dibuat.
4. Menguji interaksi tombol pada antarmuka melalui browser.
5. Mengembangkan fitur pengingat yang saat ini masih berupa simulasi.
6. Memantau perbedaan performa model pada kelompok anggota yang berbeda.

Dengan demikian, proyek telah menunjukkan kemajuan pada sisi pengembangan model, dokumentasi, dan fungsi dasar aplikasi. Akan tetapi, integrasi model final dan beberapa pengujian lanjutan masih diperlukan sebelum sistem dapat dinyatakan siap digunakan secara operasional.