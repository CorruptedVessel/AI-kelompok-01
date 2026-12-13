# Checklist Quality Assurance (QA)

## 1. Tujuan

Checklist QA digunakan untuk memastikan bahwa pengembangan Sistem Prediksi Keterlambatan Pengembalian Buku telah diperiksa dari aspek repository, eksperimen model, fairness, etika, aplikasi, dan konsistensi dokumentasi.

Status pemeriksaan ditentukan berdasarkan bukti yang tersedia di repository dan hasil pengujian program.

Keterangan:

- [x] Sudah diperiksa dan memiliki bukti.
- [ ] Belum dilakukan atau belum memiliki bukti yang memadai.
- [~] Sudah dilakukan sebagian, tetapi belum memenuhi seluruh kriteria.

## 2. Pemeriksaan Repository

- [x] Struktur folder utama repository tersedia.
- [x] Kode program tersedia di repository.
- [x] Dataset dan dokumentasi data tersedia.
- [x] Notebook eksperimen tersedia di repository.
- [x] Aplikasi Flask tersedia.
- [x] Artefak model final tersedia.
- [x] Dokumentasi model card tersedia.
- [x] Dokumentasi audit fairness tersedia.
- [x] Dokumentasi skenario pengujian tersedia.
- [x] Kontribusi QA tercatat melalui commit dan pull request.
- [x] Kontribusi anggota tim lainnya tercatat melalui commit dan pull request.

Catatan:

Repository telah memiliki dataset bersih sebanyak 1.200 transaksi, kode eksplorasi dan pelatihan model, notebook eksperimen, aplikasi Flask, artefak model, hasil evaluasi, serta dokumentasi QA dan etika.

## 3. Pemeriksaan Model

- [x] Empat kandidat model telah didefinisikan: Baseline, Logistic Regression, Random Forest, dan MLP.
- [x] Eksperimen perbandingan model menggunakan Stratified 5-fold Cross Validation telah dilakukan.
- [x] File sumber tabel hasil 5-fold Cross Validation tersedia pada `origin/main:hasil/tabel_5fold_cv.csv`.
- [x] Model final telah ditentukan, yaitu Logistic Regression.
- [x] Parameter model final telah dicatat (`C = 0.01`).
- [x] Evaluasi menggunakan data uji telah tersedia.
- [x] Confusion matrix model final telah tersedia.
- [x] Threshold model final telah ditentukan sebesar 0,411.
- [x] Artefak model final tersedia pada `app/model_terlambat.joblib`.
- [x] Kode integrasi model final ke aplikasi Flask tersedia pada implementasi terbaru `origin/main`.
- [ ] Pengujian langsung integrasi model final pada aplikasi terbaru.

### Catatan Perbandingan Model

Eksperimen proyek menggunakan empat kandidat model, yaitu Baseline, Logistic Regression, Random Forest, dan MLP. Perbandingan dilakukan menggunakan Stratified 5-fold Cross Validation.

Tabel hasil perbandingan 5-fold Cross Validation tersedia pada `origin/main:hasil/tabel_5fold_cv.csv`. Nilai rata-rata pada tabel tersebut telah diperiksa dan sesuai dengan angka perbandingan model yang digunakan dalam checklist. File sumber juga mencantumkan standar deviasi setiap metrik.

Berdasarkan hasil CV, MLP memperoleh Accuracy tertinggi sebesar 0,722, sedangkan Logistic Regression memperoleh Precision 0,452, Recall 0,622, dan F1-score 0,523. Logistic Regression dipilih sebagai model final dengan parameter `C = 0.01`.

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

Evaluasi dilakukan pada 240 sampel data uji. Model memperoleh Recall sebesar 0,827, tetapi Precision masih sebesar 0,419. Jumlah False Positive yang tinggi menunjukkan perlunya perhatian terhadap kemungkinan peringatan yang diberikan kepada anggota yang sebenarnya tidak terlambat.

## 4. Pemeriksaan Fairness dan Etika

- [x] Distribusi data mahasiswa, dosen, dan staf telah diperiksa.
- [x] Recall setiap kelompok telah dihitung.
- [x] False Positive Rate setiap kelompok telah dihitung.
- [x] False Negative dan False Positive setiap kelompok telah dicatat.
- [x] Selisih Recall antarkelompok telah dihitung.
- [x] Audit berdasarkan kategori buku telah dilakukan.
- [x] Pengaruh fitur `jarak_km` telah diuji.
- [x] `id_anggota` tidak digunakan sebagai fitur prediksi.
- [x] Rekomendasi etika penggunaan prediksi sebagai pengingat awal telah didokumentasikan.
- [~] Kesetaraan hasil prediksi masih perlu dipantau dan dievaluasi pada data aktual.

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

Selisih Recall tertinggi dan terendah adalah 0,183. Nilai tersebut memenuhi target minimum Project Charter sebesar 0,20, tetapi belum mencapai target baik sebesar 0,15.

Hasil audit per jenis anggota menggunakan 1.200 data. Hasil tersebut harus dibedakan dari evaluasi akhir yang menggunakan 240 sampel data uji.

### Hasil Audit Per Kategori Buku

| Kategori Buku | Jumlah Data | Recall | FN Rate |   FPR |
| ------------- | ----------: | -----: | ------: | ----: |
| Teks          |         619 |  0,876 |   0,124 | 0,621 |
| Referensi     |         256 |  0,727 |   0,273 | 0,508 |
| Fiksi         |         210 |  0,843 |   0,157 | 0,472 |
| Jurnal        |         115 |  0,778 |   0,222 | 0,658 |

Catatan:

Kategori referensi memiliki Recall terendah, sedangkan kategori jurnal memiliki FPR tertinggi. Perbedaan ini perlu diperhatikan dalam evaluasi fairness lanjutan.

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

Penggunaan fitur `jarak_km` meningkatkan F1 dan Recall, tetapi juga meningkatkan FPR. Fitur ini berpotensi menjadi proksi kondisi sosial ekonomi sehingga perlu diawasi. Hasil eksperimen belum cukup untuk menyatakan adanya diskriminasi maupun membuktikan bahwa fitur tersebut bebas dari dampak diskriminatif.

### Pengujian Anggota Baru

Berdasarkan `hasil/metrik_final.json`:

- Jumlah anggota baru: 36.
- Jumlah transaksi aktual terlambat: 9.
- True Positive: 3.
- False Negative: 6.
- Recall anggota baru: 0,333.
- FPR anggota baru: 0,370.

Performa pada anggota baru lebih rendah dibandingkan keseluruhan data. Kondisi ini perlu menjadi perhatian dalam pengembangan dan pemantauan model berikutnya.

## 5. Pemeriksaan Aplikasi

### Pemeriksaan Implementasi Model

- [x] Artefak model final tersedia di `app/model_terlambat.joblib`.
- [x] Aplikasi Flask mengimpor fungsi `muat_model` dan `prediksi` dari `src/fitur.py`.
- [x] Aplikasi memuat artefak model final.
- [x] Threshold model dimuat dari paket model.
- [x] Endpoint `/predict` menggunakan fungsi prediksi model.
- [x] Hasil prediksi disimpan ke basis data SQLite.
- [ ] Pengujian langsung endpoint `/predict` menggunakan aplikasi terbaru.
- [ ] Perbandingan hasil prediksi API dengan prediksi langsung model final.

Catatan:

Berdasarkan pemeriksaan kode terbaru pada `origin/main`, aplikasi Flask telah menggunakan artefak model Logistic Regression final melalui fungsi `muat_model` dan `prediksi`. Endpoint `/predict` tidak lagi menggunakan fungsi `model_tiruan()` pada implementasi terbaru.

Namun, ketersediaan kode integrasi belum membuktikan bahwa seluruh proses aplikasi berjalan tanpa kesalahan. Pengujian langsung tetap diperlukan.

### Pemeriksaan Endpoint dan Validasi

- [x] Endpoint halaman utama tersedia.
- [x] Endpoint `/form` tersedia.
- [x] Endpoint `/predict` tersedia.
- [x] Endpoint `/riwayat` tersedia.
- [x] Endpoint halaman riwayat tersedia.
- [x] Validasi kolom wajib tersedia.
- [x] Validasi jenis anggota tersedia.
- [x] Validasi rentang jumlah buku tersedia.
- [x] Validasi riwayat keterlambatan tersedia.
- [ ] Pengujian langsung seluruh endpoint pada aplikasi terbaru.
- [ ] Pengujian masukan tidak valid pada aplikasi terbaru.

Catatan:

Pemeriksaan kode menunjukkan bahwa aplikasi telah memiliki validasi terhadap data masukan dan beberapa endpoint utama. Pengujian langsung diperlukan untuk memastikan respons aplikasi sesuai dengan rancangan.

### Skenario Pengujian Aplikasi Terbaru

| No. | Skenario                      | Hasil yang Diharapkan                   | Hasil Aktual | Status      |
| --- | ----------------------------- | --------------------------------------- | ------------ | ----------- |
| 1   | Prediksi risiko keterlambatan | Probabilitas dan label dari model final | Belum diuji  | Belum diuji |
| 2   | Riwayat keterlambatan rendah  | Prediksi sesuai hasil model             | Belum diuji  | Belum diuji |
| 3   | Anggota baru                  | Prediksi tanpa kesalahan pembagian nol  | Belum diuji  | Belum diuji |
| 4   | Masukan tidak valid           | HTTP 400 dan pesan kesalahan            | Belum diuji  | Belum diuji |
| 5   | Kategori buku tidak dikenal   | Penanganan kategori tanpa crash         | Belum diuji  | Belum diuji |
| 6   | Penyimpanan riwayat           | Data tersimpan dan dapat ditampilkan    | Belum diuji  | Belum diuji |

### Catatan Pengujian Versi Sebelumnya

Pengujian terdahulu dilakukan ketika aplikasi masih menggunakan fungsi `model_tiruan()`. Pengujian tersebut mencakup prediksi, validasi input, penanganan kategori baru, dan penyimpanan riwayat.

Hasil pengujian terdahulu hanya menjadi bukti awal fungsi teknis aplikasi versi sebelumnya. Hasil tersebut tidak dapat digunakan sebagai bukti keberhasilan integrasi model final.

Pengujian ulang terhadap aplikasi terbaru diperlukan sebelum seluruh skenario dapat dinyatakan lulus.

### Pemeriksaan Antarmuka Pengguna

- [x] Template halaman utama tersedia.
- [x] Template formulir tersedia.
- [x] Template riwayat tersedia.
- [x] Template halaman informasi tersedia.
- [x] Aset statis yang dirujuk pada template utama tersedia.
- [ ] Pengujian tampilan aplikasi terbaru melalui browser.
- [ ] Pengujian interaksi tombol prediksi melalui browser.
- [ ] Pengujian interaksi tombol pengingat melalui browser.
- [~] Fungsi pengingat masih berupa simulasi dan perlu pengembangan lebih lanjut.

Catatan:

Pemeriksaan struktur kode dan template menunjukkan bahwa aplikasi telah memiliki halaman utama, formulir, riwayat, dan halaman informasi. Namun, tampilan serta interaksi aplikasi terbaru tetap perlu diperiksa langsung melalui browser.

Tombol pengingat tidak boleh dianggap sebagai fitur pengiriman pengingat sebenarnya apabila implementasinya masih berupa simulasi.

### Pemeriksaan Kompatibilitas Dependensi

- [x] Daftar dependensi tersedia pada `requirements.txt`.
- [x] Metadata versi scikit-learn disimpan pada artefak model.
- [ ] Kesesuaian versi dependensi dengan artefak model terbaru diverifikasi.
- [ ] Pengujian pemuatan model pada lingkungan yang konsisten dilakukan.
- [ ] Versi dependensi ditetapkan secara spesifik untuk meningkatkan reproduktibilitas.

Catatan:

File `requirements.txt` belum menetapkan versi spesifik setiap dependensi. Oleh karena itu, kompatibilitas lingkungan pengembangan dan artefak model masih perlu diverifikasi.

Temuan ketidaksesuaian versi dari pengujian sebelumnya tidak boleh langsung dianggap sebagai hasil pemeriksaan artefak terbaru sebelum dilakukan pengujian ulang.

## 6. Konsistensi Dokumen

- [x] Dokumentasi model card telah diperbarui berdasarkan model final.
- [x] Dokumentasi audit fairness telah diperbarui berdasarkan hasil evaluasi.
- [x] Dokumentasi skenario pengujian telah diperbarui.
- [x] Checklist QA telah disesuaikan dengan implementasi terbaru.
- [x] Confusion matrix evaluasi akhir tersedia pada `origin/main:hasil/gambar_confusion_matrix.png` dan sesuai dengan metrik final.
- [~] File `origin/main:hasil/confusion_matrix_terbaik.png` merupakan artefak percobaan lama yang tidak sinkron dengan model final dan perlu dibersihkan sebelum rilis.
- [x] Tabel audit FN dan FP tersedia.
- [x] Tabel pengujian `jarak_km` tersedia.
- [x] Hasil evaluasi anggota baru tersedia.
- [x] Hasil evaluasi final tersedia pada `origin/main:hasil/metrik_final.json`.
- [x] Tabel Cross Validation tersedia pada `origin/main:hasil/tabel_5fold_cv.csv`.
- [ ] Angka evaluasi pada laporan akhir dan slide dicocokkan.
- [ ] Screenshot dan tabel akhir diverifikasi kembali.
- [ ] Seluruh dokumentasi diperiksa kembali setelah pengujian aplikasi terbaru.

## 7. Kesimpulan Pemeriksaan QA

Berdasarkan pemeriksaan repository, evaluasi model, audit fairness, dan implementasi aplikasi, proyek telah memiliki komponen utama untuk sistem prediksi keterlambatan pengembalian buku.

Model final menggunakan Logistic Regression dengan parameter `C = 0.01` dan threshold 0,411. Pada 240 sampel data uji, model memperoleh Accuracy 0,588, Precision 0,419, Recall 0,827, F1-score 0,556, dan ROC-AUC 0,721.

Audit fairness menunjukkan adanya perbedaan performa berdasarkan jenis anggota dan kategori buku. Selisih Recall antarkelompok anggota sebesar 0,183 memenuhi target minimum, tetapi belum mencapai target baik. Performa anggota baru juga perlu mendapatkan perhatian karena Recall yang diperoleh sebesar 0,333.

Dari sisi aplikasi, pemeriksaan kode terbaru menunjukkan bahwa model final telah diintegrasikan ke aplikasi Flask melalui fungsi pemuatan dan prediksi model. Aplikasi juga memiliki endpoint prediksi, validasi input, serta penyimpanan dan pengambilan riwayat menggunakan SQLite.

Meskipun demikian, pengujian langsung terhadap aplikasi terbaru masih diperlukan. Beberapa pekerjaan lanjutan meliputi:

1. Menguji pemuatan model final dan endpoint `/predict`.
2. Menguji seluruh skenario input valid dan tidak valid.
3. Memastikan hasil prediksi API sesuai dengan hasil prediksi langsung model.
4. Menguji penyimpanan dan pengambilan riwayat.
5. Memeriksa tampilan dan interaksi antarmuka melalui browser.
6. Memverifikasi kompatibilitas dependensi.
7. Mengembangkan fitur pengingat yang saat ini masih berupa simulasi.

Dengan demikian, proyek telah memiliki model final, hasil evaluasi, audit fairness, dokumentasi QA, dan implementasi integrasi model pada kode aplikasi. Namun, sistem belum dapat dinyatakan siap digunakan secara operasional sebelum pengujian langsung aplikasi terbaru dan pemeriksaan lanjutan diselesaikan.
