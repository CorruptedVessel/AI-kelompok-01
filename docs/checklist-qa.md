# Checklist Quality Assurance (QA)

Pembaruan terakhir: 14 Desember 2026.

## 1. Tujuan

Checklist QA digunakan untuk memastikan bahwa pengembangan sistem prediksi keterlambatan pengembalian buku telah diperiksa dari aspek repository, eksperimen model, fairness, etika, aplikasi, dan konsistensi dokumentasi.

Status setiap pemeriksaan ditentukan berdasarkan bukti yang tersedia di repository dan hasil pengujian program.

Keterangan:
- [x] Sudah diperiksa dan memiliki bukti.
- [ ] Belum dilakukan atau belum memiliki bukti yang memadai.
- [~] Sudah dilakukan sebagian, tetapi belum memenuhi seluruh kriteria.

## 2. Pemeriksaan Repository

- [x] Struktur folder utama repository tersedia.
- [x] Kode program tersedia di repository (`src/`, `app/`).
- [x] Dataset dan dokumentasi data tersedia (`data/`).
- [x] Notebook eksperimen tersedia (`notebooks/01_eksperimen_model.ipynb`).
- [x] Aplikasi Flask tersedia dan dapat dijalankan (`python app/app.py`).
- [x] Dokumentasi model card, audit fairness, dan skenario pengujian tersedia di `docs/`.
- [x] README tersedia di folder utama dan di setiap subfolder.
- [x] Kontribusi QA, Data Engineer, Model Engineer, dan App Engineer tercatat melalui commit.
- [x] Tidak ada berkas `.env` atau `.db` yang ter-commit.
- [ ] Berkas lama di `hasil/` yang tidak sinkron dengan model final belum dihapus (`analisis_perbaikan_dan_FN_FP.md`, `analisis_fn_fp_per_jenis.csv`, `confusion_matrix_terbaik.png`, `fn_fp_per_jenis.png`).
- [ ] Tag rilis `v1.0` belum dibuat.

Catatan:
Repository memiliki dataset bersih 1.200 transaksi, kode pelatihan, hasil evaluasi, aplikasi Flask dengan model final, dan dokumentasi QA.

## 3. Pemeriksaan Model

- [x] Empat kandidat model didefinisikan: Baseline, Logistic Regression, Random Forest, dan MLP.
- [x] Perbandingan model menggunakan 5-fold Cross Validation dijalankan.
- [x] Precision, Recall, F1-score, dan Accuracy dicantumkan pada hasil Cross Validation (`hasil/tabel_5fold_cv.csv`).
- [x] Confusion matrix tersedia (`hasil/gambar_confusion_matrix.png`).
- [x] Evaluasi menggunakan data uji dilakukan satu kali (`hasil/metrik_final.json`).
- [x] Model final ditetapkan: Logistic Regression dengan class weight seimbang dan threshold 0,411.
- [x] Model final disimpan sebagai berkas (`app/model_terlambat.joblib`).
- [x] Model final terintegrasi dengan aplikasi Flask.
- [x] Threshold dipilih dari prediksi cross-validation pada data latih.
- [x] OneHotEncoder dan StandardScaler berada di dalam ColumnTransformer dan Pipeline.

Hasil Cross Validation (data latih):

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Baseline | 0,689 | 0,000 | 0,000 | 0,000 |
| Logistic Regression | 0,647 | 0,452 | 0,622 | 0,523 |
| Random Forest | 0,631 | 0,429 | 0,545 | 0,480 |
| MLP | 0,722 | 0,598 | 0,341 | 0,433 |

Hasil model final pada data uji (240 transaksi):

| Metrik | Hasil | Target |
|---|---:|---|
| F1-score | 0,556 | Minimal 0,50, baik 0,55: **baik** |
| Recall | 0,827 | Minimal 0,65, baik 0,70, sangat baik 0,75: **sangat baik** |
| Precision | 0,419 | Tidak ditargetkan |

Catatan:
Recall tinggi dicapai dengan harga pengingat berlebih: 61,7% transaksi uji menerima pengingat, termasuk 86 yang tidak diperlukan. Hasil data uji dipakai untuk pelaporan, bukan untuk memilih model atau threshold.

## 4. Pemeriksaan Fairness dan Etika

- [x] Distribusi data mahasiswa, dosen, dan staf diperiksa.
- [x] Recall setiap kelompok berdasarkan prediksi model dihitung.
- [x] False Positive Rate setiap kelompok dihitung.
- [x] Selisih Recall antarkelompok dibandingkan dengan target proyek: 0,183 (memenuhi minimum 0,20, belum mencapai target baik 0,15).
- [x] Pengaruh fitur `jarak_km` diuji: tanpa fitur ini F1 0,546 dan Recall 0,707, target tetap terpenuhi.
- [x] `id_anggota` tidak digunakan sebagai fitur prediksi.
- [x] Rekomendasi etika penggunaan prediksi sebagai pengingat awal didokumentasikan, termasuk larangan denda, pemblokiran, dan penilaian kedisiplinan.
- [x] Kinerja pada anggota baru diperiksa: Recall 0,333 pada 36 transaksi, ditampilkan sebagai peringatan di aplikasi.
- [~] Pseudonimisasi `id_anggota` menggunakan hash SHA-256 dengan awalan tetap, belum salt rahasia. Dapat diterima untuk data sintetis, tetapi perlu salt rahasia pada data sebenarnya.

Hasil audit per jenis anggota:

| Jenis Anggota | Jumlah | Recall | FPR |
|---|---:|---:|---:|
| Mahasiswa | 940 | 0,859 | 0,601 |
| Dosen | 150 | 0,676 | 0,405 |
| Staf | 110 | 0,735 | 0,579 |

Catatan:
Selisih FPR antarkelompok 0,196 (batas kesepakatan kelompok 0,20). Dosen dan staf masing-masing hanya 34 transaksi terlambat, sehingga angkanya tidak stabil. Belum dapat disimpulkan bahwa model bebas dari bias; ketimpangan beban pengingat terhadap mahasiswa dan staf dicatat sebagai keterbatasan.

## 5. Pemeriksaan Aplikasi

Pengujian memakai model final (threshold 0,411).

- [x] Prediksi anggota dengan risiko keterlambatan tinggi berhasil (probabilitas 0,869, terlambat).
- [x] Prediksi anggota dengan risiko keterlambatan rendah berhasil (probabilitas 0,171, tidak terlambat).
- [x] Sistem menangani anggota baru tanpa kesalahan perhitungan dan menampilkan peringatan.
- [x] Sistem menolak masukan yang tidak valid dengan HTTP 400 dan pesan yang jelas.
- [x] Sistem menerima kategori buku baru dan memberikan peringatan.
- [x] Riwayat lima permintaan pengujian berhasil disimpan dan ditampilkan melalui endpoint `/riwayat`.
- [x] Tombol "Kirim pengingat" aktif hanya untuk transaksi yang diprediksi terlambat.

Catatan:
Enam dari enam skenario pengujian lulus pada aplikasi dengan model final. Rincian ada di `docs/skenario-pengujian.md`.

## 6. Konsistensi Dokumen

- [x] Dokumentasi model card tersedia dan memuat hasil final.
- [x] Dokumentasi audit fairness tersedia dan memuat hasil per jenis anggota dan kategori buku.
- [x] Dokumentasi skenario pengujian API tersedia dan memakai model final.
- [x] Angka evaluasi di dokumen QA sama dengan `hasil/metrik_final.json` (threshold 0,411, F1 0,556, Recall 0,827, Precision 0,419).
- [x] Nama model final seragam: Logistic Regression dengan class weight seimbang.
- [ ] Angka evaluasi pada laporan teknis dan slide perlu dicocokkan dengan `hasil/metrik_final.json`.
- [ ] Tangkapan layar pengujian aplikasi perlu dilampirkan.
- [ ] Tautan video demo belum dicantumkan di README utama.

## 7. Kesimpulan Pemeriksaan QA

Berdasarkan pemeriksaan repository dan pengujian yang dilakukan, seluruh komponen utama telah tersedia dan dapat dijalankan: dataset, perbandingan empat kandidat model, model final dengan threshold dari data latih, evaluasi pada data uji, aplikasi Flask yang terhubung dengan model final, audit fairness per jenis anggota, pengujian fitur `jarak_km`, serta dokumentasi QA dan etika.

Hasil utama: F1-score 0,556 dan Recall 0,827 pada data uji, memenuhi target proyek. Selisih Recall antarkelompok 0,183 memenuhi target minimum tetapi belum mencapai target baik. Keterbatasan utama adalah precision rendah (0,419), kelompok dosen, staf, dan anggota baru yang kecil, serta penggunaan data sintetis.

Pekerjaan yang tersisa bersifat administratif: menghapus berkas lama di `hasil/`, mencocokkan angka laporan dan slide, mencantumkan tautan video, dan membuat tag `v1.0`.

Dengan demikian, status QA keseluruhan adalah **SELESAI, DENGAN CATATAN ADMINISTRATIF**.
