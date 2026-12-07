# Checklist Quality Assurance (QA)

## 1. Tujuan

Checklist QA digunakan untuk memastikan bahwa hasil pengembangan sistem prediksi keterlambatan pengembalian buku sudah diperiksa dan memiliki informasi yang konsisten antara kode program, laporan, slide presentasi, dan repository GitHub.

## 2. Pemeriksaan Repository

- [ ] Struktur folder repository sudah sesuai dengan rancangan proyek.
- [ ] Kode program sudah tersedia di repository.
- [ ] Dataset dan dokumentasinya sudah tersedia.
- [ ] Notebook eksperimen sudah tersedia.
- [ ] Aplikasi sudah tersedia dan dapat dijalankan.
- [ ] Dokumentasi model card sudah tersedia.
- [ ] Setiap anggota memiliki kontribusi yang tercatat melalui commit.

## 3. Pemeriksaan Model

- [ ] Empat model sudah dibandingkan: Baseline, Logistic Regression, Random Forest, dan MLP.
- [ ] Proses evaluasi menggunakan 5-fold Cross Validation.
- [ ] Hasil evaluasi mencantumkan Accuracy, Precision, Recall, dan F1-score.
- [ ] Confusion matrix sudah diperiksa.
- [ ] Model final sudah ditentukan berdasarkan hasil evaluasi.
- [ ] Hasil pengujian menggunakan threshold sudah dicatat jika diterapkan.

## 4. Pemeriksaan Fairness dan Etika

- [ ] Audit dilakukan terhadap kelompok mahasiswa, dosen, dan staf.
- [ ] Recall setiap kelompok sudah dihitung.
- [ ] False Positive Rate setiap kelompok sudah diperiksa.
- [ ] Selisih Recall antarkelompok sudah dibandingkan dengan target proyek.
- [ ] Pengaruh fitur `jarak_km` sudah diperiksa.
- [ ] Identitas anggota tidak digunakan sebagai fitur prediksi.
- [ ] Hasil prediksi hanya digunakan untuk pemberian pengingat awal.

## 5. Pemeriksaan Aplikasi

- [ ] Prediksi anggota dengan risiko keterlambatan tinggi berjalan sesuai harapan.
- [ ] Prediksi anggota dengan risiko keterlambatan rendah berjalan sesuai harapan.
- [ ] Sistem dapat menangani anggota baru.
- [ ] Sistem menolak masukan yang tidak valid.
- [ ] Sistem dapat menangani kategori buku baru.
- [ ] Riwayat prediksi tersimpan dan dapat ditampilkan.

## 6. Konsistensi Dokumen

- [ ] Angka evaluasi pada laporan sama dengan hasil eksperimen.
- [ ] Angka evaluasi pada slide sama dengan laporan.
- [ ] Nama model final sama pada laporan, slide, dan repository.
- [ ] Hasil audit fairness konsisten pada seluruh dokumen.
- [ ] Screenshot dan tabel sesuai dengan hasil program.
- [ ] Kesimpulan tidak bertentangan dengan hasil evaluasi.

## 7. Catatan Pemeriksaan

Checklist ini masih berupa daftar pemeriksaan awal. Setiap poin akan ditandai setelah bukti pemeriksaan tersedia.

Status keseluruhan: **Belum selesai — menunggu integrasi dan hasil pengujian kelompok.**
