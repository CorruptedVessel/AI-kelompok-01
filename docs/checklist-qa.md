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
- [ ] Notebook eksperimen tersedia dan dapat diperiksa.
- [x] Aplikasi Flask tersedia dan dapat dijalankan.
- [x] Dokumentasi model card tersedia.
- [x] Kontribusi QA tercatat melalui commit.
- [x] Kontribusi Data Engineer tercatat melalui commit dan pull request.

Catatan:
Repository sudah memiliki dataset bersih sebanyak 1.200 data, kode eksplorasi, kode eksperimen model, aplikasi Flask, dan dokumentasi QA. Notebook eksperimen belum ditemukan pada pemeriksaan repository.

## 3. Pemeriksaan Model

- [x] Empat kandidat model sudah didefinisikan: Baseline, Logistic Regression, Random Forest, dan MLP.
- [x] Perbandingan model menggunakan 5-fold Cross Validation sudah dijalankan.
- [~] Precision, Recall, dan F1-score sudah diperoleh dari hasil Cross Validation.
- [ ] Accuracy belum dicantumkan pada hasil Cross Validation.
- [ ] Confusion matrix belum tersedia.
- [ ] Evaluasi menggunakan data uji belum dilakukan.
- [ ] Model final belum ditetapkan berdasarkan evaluasi data uji.
- [ ] Model final belum disimpan sebagai file.
- [ ] Integrasi model Machine Learning final ke aplikasi Flask belum dilakukan.

Hasil Cross Validation sementara:

| Model | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Baseline | 0,000 | 0,000 | 0,000 |
| Logistic Regression | 0,447 | 0,632 | 0,521 |
| Random Forest | 0,397 | 0,512 | 0,446 |
| MLP | 0,569 | 0,251 | 0,346 |

Catatan:
Logistic Regression memperoleh F1-score tertinggi sebesar 0,521. Namun, hasil tersebut merupakan rata-rata Cross Validation pada data latih, bukan hasil evaluasi akhir pada data uji. Model belum dapat dinyatakan sebagai model final.

## 4. Pemeriksaan Fairness dan Etika

- [x] Distribusi data mahasiswa, dosen, dan staf sudah diperiksa.
- [ ] Recall setiap kelompok berdasarkan prediksi model belum dihitung.
- [ ] False Positive Rate setiap kelompok belum dihitung.
- [ ] Selisih Recall antarkelompok belum dapat dibandingkan dengan target proyek.
- [ ] Pengaruh fitur `jarak_km` terhadap hasil prediksi belum diuji.
- [x] `id_anggota` tidak digunakan sebagai fitur prediksi dalam kode eksperimen.
- [x] Rekomendasi etika penggunaan prediksi sebagai pengingat awal sudah didokumentasikan.

Distribusi awal dataset:

| Jenis Anggota | Jumlah Data | Terlambat | Persentase Terlambat |
|---|---:|---:|---:|
| Mahasiswa | 940 | 306 | 32,6% |
| Dosen | 150 | 34 | 22,7% |
| Staf | 110 | 34 | 30,9% |
| Total | 1.200 | 374 | 31,2% |

Catatan:
Data di atas merupakan distribusi awal dataset, bukan hasil audit fairness berdasarkan prediksi model. Belum dapat disimpulkan bahwa model bebas dari bias.

## 5. Pemeriksaan Aplikasi

- [x] Prediksi anggota dengan risiko keterlambatan tinggi berhasil dijalankan.
- [x] Prediksi anggota dengan risiko keterlambatan rendah berhasil dijalankan.
- [x] Sistem menangani anggota baru tanpa kesalahan perhitungan.
- [x] Sistem menolak masukan yang tidak valid dengan HTTP 400.
- [x] Sistem menerima kategori buku baru dan memberikan peringatan.
- [x] Riwayat lima permintaan pengujian berhasil disimpan dan ditampilkan melalui endpoint `/riwayat`.

Catatan:
Enam skenario pengujian API berhasil secara teknis. Pengujian menggunakan fungsi `model_tiruan`, bukan model Machine Learning final. Oleh karena itu, keberhasilan pengujian aplikasi belum membuktikan performa model final.

## 6. Konsistensi Dokumen

- [x] Dokumentasi model card tersedia.
- [x] Dokumentasi audit fairness tersedia.
- [x] Dokumentasi skenario pengujian API tersedia.
- [~] Angka evaluasi sudah dicatat berdasarkan hasil eksperimen yang tersedia.
- [ ] Angka evaluasi final pada laporan dan slide belum dapat diverifikasi.
- [ ] Nama model final belum dapat diseragamkan karena model final belum ditetapkan.
- [~] Kesimpulan QA sudah disesuaikan dengan keterbatasan implementasi saat ini.
- [ ] Screenshot dan tabel akhir perlu dicocokkan kembali dengan hasil program.

## 7. Kesimpulan Pemeriksaan QA

Berdasarkan pemeriksaan repository dan pengujian yang telah dilakukan, beberapa komponen proyek sudah tersedia dan dapat dijalankan, meliputi dataset, eksplorasi data, perbandingan empat kandidat model menggunakan 5-fold Cross Validation, aplikasi Flask, serta dokumentasi QA dan etika.

Pengujian API terhadap enam skenario berhasil secara teknis. Namun, aplikasi masih menggunakan fungsi `model_tiruan`, sehingga belum terhubung dengan model Machine Learning final.

Selain itu, evaluasi model menggunakan data uji, confusion matrix, audit fairness berdasarkan hasil prediksi, dan pengujian pengaruh fitur `jarak_km` masih belum tersedia.

Dengan demikian, status QA keseluruhan adalah **SELESAI SEBAGIAN**. Proyek masih memerlukan penyelesaian integrasi model, evaluasi akhir, dan audit fairness sebelum dapat dinyatakan memenuhi seluruh kriteria pengujian.