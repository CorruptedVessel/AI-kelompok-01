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

- [x] Prediksi anggota dengan risiko keterlambatan tinggi berhasil diuji menggunakan fungsi model tiruan.
- [x] Prediksi anggota dengan risiko keterlambatan rendah berhasil diuji menggunakan fungsi model tiruan.
- [x] Sistem menangani anggota baru tanpa kesalahan perhitungan pada pengujian sebelumnya.
- [x] Sistem menolak masukan tidak valid dengan HTTP 400 pada pengujian sebelumnya.
- [x] Sistem menerima kategori buku baru dan memberikan peringatan pada pengujian sebelumnya.
- [x] Riwayat lima permintaan pengujian berhasil disimpan dan ditampilkan melalui endpoint `/riwayat`.
- [ ] Integrasi artefak model final ke endpoint `/predict`.
- [ ] Pengujian ulang enam skenario API menggunakan model Machine Learning final.
- [ ] Verifikasi prediksi API terhadap hasil prediksi langsung dari model final.

Catatan:

Enam skenario pengujian API sebelumnya berhasil secara teknis, tetapi masih menggunakan fungsi `model_tiruan`. Berdasarkan pemeriksaan `app/app.py` pada `origin/main`, endpoint `/predict` masih memanggil `model_tiruan(data)`. Dengan demikian, integrasi model final belum dapat dinyatakan selesai.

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

Berdasarkan pemeriksaan repository, pengembangan model telah mencapai tahap evaluasi akhir. Empat kandidat model telah dibandingkan menggunakan 5-fold Cross Validation dan Logistic Regression dipilih sebagai model final dengan parameter C = 0,01 dan threshold 0,411.

Pada pengujian akhir, model memperoleh Accuracy 0,588, Precision 0,419, Recall 0,827, F1-score 0,556, dan ROC-AUC 0,721. Hasil ini menunjukkan kemampuan mendeteksi keterlambatan yang cukup tinggi, tetapi jumlah False Positive masih perlu diperhatikan.

Audit fairness telah menyediakan hasil berdasarkan jenis anggota dan kategori buku. Pengujian fitur `jarak_km` juga telah dilakukan. Hasil menunjukkan adanya perbedaan performa antarkelompok dan peningkatan False Positive Rate ketika fitur jarak digunakan. Hasil tersebut perlu ditinjau dengan mempertimbangkan konsistensi protokol evaluasi.

Pengujian API sebelumnya berhasil pada enam skenario, tetapi masih menggunakan fungsi `model_tiruan`. Pemeriksaan kode menunjukkan bahwa model Machine Learning final belum terintegrasi dengan endpoint Flask.

Dengan demikian, status QA keseluruhan adalah **SELESAI SEBAGIAN**. Pekerjaan yang masih perlu diselesaikan meliputi integrasi model final ke Flask, pengujian ulang API dengan model asli, pembaruan model card dan audit fairness, serta verifikasi konsistensi laporan akhir.
