# Skenario Pengujian Aplikasi

## 1. Tujuan Pengujian

Pengujian dilakukan untuk memeriksa fungsi aplikasi Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan, terutama integrasi antara aplikasi Flask, model machine learning final, dan basis data SQLite.

Pemeriksaan mencakup proses prediksi, validasi masukan, penanganan anggota baru, kategori buku yang tidak dikenal, serta penyimpanan dan pengambilan riwayat prediksi.

Dokumen ini membedakan antara pemeriksaan kode dan pengujian langsung. Keberadaan fungsi pada kode tidak otomatis membuktikan bahwa fungsi tersebut telah berhasil dijalankan.

## 2. Implementasi yang Diperiksa

Berdasarkan pemeriksaan kode `app/app.py` pada `origin/main` terbaru, aplikasi telah menggunakan:

- Fungsi `muat_model()` dan `prediksi()` dari `src/fitur.py`.
- Artefak model `app/model_terlambat.joblib`.
- Threshold yang diambil dari paket model.
- Validasi data sebelum proses prediksi.
- Basis data SQLite untuk menyimpan riwayat prediksi.
- Endpoint `/predict` untuk menghasilkan prediksi.
- Endpoint `/riwayat` untuk mengambil riwayat prediksi.

Pemeriksaan tersebut merupakan pemeriksaan statis terhadap kode. Pengujian langsung pada aplikasi tetap diperlukan untuk memastikan seluruh fungsi berjalan sesuai rancangan.

## 3. Skenario Pengujian

### Pengujian 1 — Prediksi Risiko Keterlambatan

- **Kondisi:** Pengguna mengirimkan data peminjaman yang valid melalui endpoint `/predict`.
- **Tujuan:** Memastikan aplikasi memuat dan menggunakan model Logistic Regression final.
- **Hasil yang diharapkan:** Sistem mengembalikan probabilitas, label prediksi, dan threshold yang digunakan model.
- **Dasar pemeriksaan kode:** Fungsi `prediksi(PAKET, ...)` pada `app/app.py`.
- **Status:** Belum diuji langsung.

### Pengujian 2 — Anggota dengan Riwayat Keterlambatan Rendah

- **Kondisi:** Anggota memiliki riwayat peminjaman dan keterlambatan yang rendah.
- **Tujuan:** Memeriksa apakah sistem dapat menghasilkan prediksi berdasarkan masukan riwayat anggota.
- **Hasil yang diharapkan:** Sistem memberikan probabilitas dan label prediksi tanpa kesalahan pemrosesan.
- **Dasar pemeriksaan kode:** Data yang telah divalidasi diteruskan ke fungsi `prediksi()`.
- **Status:** Belum diuji langsung.

### Pengujian 3 — Anggota Baru

- **Kondisi:** Anggota belum memiliki riwayat peminjaman (`riwayat_pinjam = 0`).
- **Tujuan:** Memastikan sistem dapat menangani anggota baru dan memberikan informasi keterbatasan prediksi.
- **Hasil yang diharapkan:** Sistem menghasilkan prediksi dan memberikan peringatan bahwa prediksi anggota baru menggunakan nilai default untuk fitur riwayat.
- **Dasar pemeriksaan kode:** Penentuan `anggota_baru` dan pesan peringatan pada endpoint `/predict`.
- **Status:** Belum diuji langsung.

### Pengujian 4 — Masukan Tidak Valid

- **Kondisi:** Pengguna mengirimkan JSON kosong, data bukan objek JSON, jumlah buku negatif, atau kolom wajib yang kosong.
- **Tujuan:** Memastikan validasi dilakukan sebelum proses prediksi.
- **Hasil yang diharapkan:** Sistem menolak masukan tidak valid dan memberikan respons HTTP 400 beserta informasi kesalahan.
- **Dasar pemeriksaan kode:** Fungsi `validasi()` dan pemeriksaan JSON pada endpoint `/predict`.
- **Status:** Belum diuji langsung.

### Pengujian 5 — Kategori Buku yang Tidak Dikenal

- **Kondisi:** Pengguna mengirimkan kategori buku yang tidak termasuk kategori yang dikenal aplikasi.
- **Tujuan:** Memeriksa penanganan kategori yang tidak dikenal oleh aplikasi maupun model.
- **Hasil yang diharapkan:** Sistem memproses prediksi sesuai konfigurasi preprocessing model dan memberikan peringatan bahwa kategori buku tidak dikenal.
- **Dasar pemeriksaan kode:** Penentuan `kategori_dikenal` dan penambahan peringatan pada endpoint `/predict`.
- **Status:** Belum diuji langsung.

### Pengujian 6 — Penyimpanan dan Pengambilan Riwayat Prediksi

- **Kondisi:** Pengguna mengirimkan permintaan prediksi yang valid.
- **Tujuan:** Memastikan hasil prediksi disimpan ke SQLite dan dapat diambil melalui endpoint `/riwayat`.
- **Hasil yang diharapkan:** Data prediksi tersimpan dan endpoint `/riwayat` mengembalikan jumlah serta daftar maksimal 20 riwayat terbaru.
- **Dasar pemeriksaan kode:** Perintah `INSERT` pada endpoint `/predict` dan `SELECT` pada endpoint `/riwayat`.
- **Status:** Belum diuji langsung.

## 4. Tabel Rekapitulasi Pengujian

| No. | Skenario | Hasil yang Diharapkan | Hasil Aktual | Status |
|---|---|---|---|---|
| 1 | Prediksi risiko keterlambatan | Probabilitas dan label dari model final | Belum diuji | Belum diuji |
| 2 | Riwayat keterlambatan rendah | Prediksi sesuai masukan | Belum diuji | Belum diuji |
| 3 | Anggota baru | Prediksi dan peringatan keterbatasan | Belum diuji | Belum diuji |
| 4 | Masukan tidak valid | HTTP 400 dan pesan kesalahan | Belum diuji | Belum diuji |
| 5 | Kategori buku tidak dikenal | Prediksi dan peringatan kategori | Belum diuji | Belum diuji |
| 6 | Penyimpanan riwayat | Data tersimpan dan dapat diambil | Belum diuji | Belum diuji |

## 5. Catatan Pemeriksaan Kode

Pemeriksaan statis terhadap `origin/main` menunjukkan bahwa aplikasi telah memiliki fungsi integrasi model final, validasi masukan, penanganan anggota baru, penanganan kategori yang tidak dikenal, serta penyimpanan dan pengambilan riwayat.

Meskipun demikian, pemeriksaan kode belum membuktikan keberhasilan eksekusi seluruh fungsi tersebut.

Beberapa aspek tambahan yang masih perlu diperiksa melalui pengujian langsung meliputi:

1. Kesesuaian hasil prediksi aplikasi dengan hasil pemanggilan model secara langsung.
2. Penanganan nilai numerik tidak valid, seperti NaN dan Infinity.
3. Penanganan jumlah buku dan jumlah riwayat yang seharusnya berupa bilangan bulat.
4. Keberhasilan penyimpanan dan pengambilan riwayat setelah aplikasi dijalankan.
5. Kesesuaian versi scikit-learn dengan versi yang digunakan ketika artefak model dibuat.

## 6. Catatan Pengujian Versi Sebelumnya

Pengujian versi sebelumnya dilakukan ketika aplikasi masih menggunakan fungsi model tiruan (`model_tiruan`).

Pengujian tersebut mencakup prediksi risiko tinggi, prediksi risiko rendah, anggota baru, validasi masukan, kategori buku baru, dan penyimpanan riwayat.

Hasil pengujian versi tersebut hanya menjadi bukti awal fungsi teknis aplikasi. Hasil probabilitas dan labelnya tidak dapat digunakan untuk menggambarkan performa model machine learning final.

## 7. Kesimpulan

Berdasarkan pemeriksaan kode pada `origin/main` terbaru, integrasi model Logistic Regression final ke aplikasi Flask telah tersedia. Aplikasi juga memiliki mekanisme validasi masukan, penanganan anggota baru dan kategori tidak dikenal, serta penyimpanan dan pengambilan riwayat prediksi.

Namun, enam skenario pengujian pada dokumen ini belum dinyatakan lulus karena belum dilakukan pengujian langsung terhadap versi aplikasi terbaru. Hasil pengujian perlu dilengkapi dengan bukti eksekusi sebelum statusnya diperbarui.