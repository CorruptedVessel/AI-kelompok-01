# Skenario Pengujian Aplikasi

## 1. Tujuan Pengujian

Pengujian dilakukan untuk memastikan bahwa Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan dapat menerima masukan pengguna, menghasilkan prediksi dengan model machine learning final, menangani masukan yang tidak valid, serta menyimpan riwayat prediksi dengan baik.

## 2. Skenario Pengujian

### Pengujian 1 — Anggota dengan Risiko Keterlambatan Tinggi

- **Kondisi:** Anggota berjenis mahasiswa, meminjam 5 buku teks, berada pada akhir semester, dan memiliki riwayat keterlambatan 8 dari 10 peminjaman sebelumnya.
- **Tujuan:** Menguji kemampuan sistem mengenali anggota dengan risiko keterlambatan tinggi.
- **Hasil yang diharapkan:** Sistem menghasilkan prediksi terlambat dengan probabilitas yang relatif tinggi dan tombol pengingat aktif.

### Pengujian 2 — Anggota dengan Risiko Keterlambatan Rendah

- **Kondisi:** Anggota berjenis dosen, meminjam 1 buku referensi, dan tidak memiliki riwayat keterlambatan dari 20 peminjaman sebelumnya.
- **Tujuan:** Menguji kemampuan sistem mengenali anggota dengan risiko keterlambatan rendah.
- **Hasil yang diharapkan:** Sistem menghasilkan prediksi tidak terlambat dan tombol pengingat tidak aktif.

### Pengujian 3 — Anggota Baru

- **Kondisi:** Anggota belum memiliki riwayat peminjaman (`riwayat_pinjam = 0`).
- **Tujuan:** Memastikan sistem dapat menangani anggota yang belum mempunyai riwayat transaksi.
- **Hasil yang diharapkan:** Sistem tetap menghasilkan prediksi tanpa kesalahan perhitungan, seperti pembagian dengan nol, dan menampilkan peringatan bahwa prediksi kurang pasti.

### Pengujian 4 — Masukan Tidak Valid

- **Kondisi:** Pengguna memasukkan jumlah buku bernilai negatif (`jumlah_buku = -2`) atau tidak mengisi jenis anggota.
- **Tujuan:** Menguji validasi masukan pada aplikasi.
- **Hasil yang diharapkan:** Sistem menolak masukan yang tidak valid dan memberikan pesan kesalahan yang jelas dengan respons HTTP 400.

### Pengujian 5 — Kategori Buku Baru

- **Kondisi:** Pengguna memasukkan kategori buku yang belum pernah ditemukan pada data pelatihan, misalnya `majalah`.
- **Tujuan:** Memastikan sistem dapat menangani kategori baru.
- **Hasil yang diharapkan:** Sistem tidak mengalami crash, tetap memproses prediksi melalui penanganan kategori yang belum dikenal (`handle_unknown`), dan menampilkan peringatan.

### Pengujian 6 — Penyimpanan Riwayat Prediksi

- **Kondisi:** Pengguna mengirimkan lima permintaan prediksi secara berurutan.
- **Tujuan:** Memastikan setiap permintaan prediksi tersimpan dalam basis data.
- **Hasil yang diharapkan:** Lima permintaan tersimpan sebagai lima baris data dan dapat ditampilkan melalui endpoint `/riwayat`.

## 3. Tabel Rekapitulasi Pengujian

Pengujian dijalankan pada aplikasi Flask yang terhubung dengan model final (`app/model_terlambat.joblib`, threshold 0,411).

| No. | Skenario | Hasil yang Diharapkan | Hasil Aktual | Status |
| --- | -------- | --------------------- | ------------ | ------ |
| 1 | Risiko keterlambatan tinggi | Prediksi terlambat dengan probabilitas tinggi, tombol pengingat aktif | HTTP 200, probabilitas 0,869, label Terlambat | Lulus |
| 2 | Risiko keterlambatan rendah | Prediksi tidak terlambat | HTTP 200, probabilitas 0,171, label Tidak terlambat | Lulus |
| 3 | Anggota baru | Prediksi tanpa kesalahan pembagian nol | HTTP 200, probabilitas 0,584, label Terlambat, peringatan "Anggota baru tanpa riwayat" ditampilkan | Lulus |
| 4 | Masukan tidak valid | Ditolak dengan pesan kesalahan | `jumlah_buku = -2`: HTTP 400, "'jumlah_buku' harus antara 1 sampai 5." Jenis anggota kosong: HTTP 400, "'jenis_anggota' tidak boleh kosong." | Lulus |
| 5 | Kategori buku baru | Sistem tetap memproses prediksi | HTTP 200, probabilitas 0,858, peringatan "Kategori buku baru, tidak dikenal model." | Lulus |
| 6 | Penyimpanan riwayat | Lima permintaan valid tersimpan | Lima permintaan dengan ID QA01 berstatus HTTP 200; `/riwayat` menampilkan 5 baris | Lulus |

Ringkasan: **6 dari 6 skenario lulus** (target panduan: minimal 4 dari 6, baik 5 dari 6, sangat baik 6 dari 6).

## 4. Catatan

Pengujian dilakukan dengan model machine learning final, sehingga probabilitas pada tabel merupakan keluaran model sebenarnya. Nilai probabilitas dapat berbeda tipis bila dijalankan pada versi pustaka yang berbeda; status lulus ditentukan oleh label dan perilaku sistem.

Catatan hasil per skenario:

- **Skenario 1 dan 2:** model memisahkan anggota berisiko tinggi (0,869) dan rendah (0,171) dengan jelas terhadap threshold 0,411.
- **Skenario 3:** `rasio_telat` memakai nilai default 0,0 sehingga tidak terjadi pembagian dengan nol. Hasil terlambat pada contoh ini tidak menunjukkan keandalan model untuk anggota baru. Pada data, recall anggota baru hanya 0,333 (3 dari 9 keterlambatan, 36 transaksi), sehingga aplikasi menampilkan peringatan.
- **Skenario 5:** kategori yang tidak dikenal diperlakukan tanpa kontribusi kategori oleh OneHotEncoder. Probabilitasnya tidak dapat dianggap andal, dan karena itu peringatan ditampilkan.
- **Skenario 6:** semua permintaan tersimpan di log SQLite dan dapat dilihat melalui endpoint `/riwayat` maupun halaman Riwayat Prediksi.

Pengujian antarmuka (form petugas): tombol "Kirim pengingat" aktif hanya ketika prediksi berisiko terlambat (skenario 1) dan tetap nonaktif ketika tidak berisiko (skenario 2).

Penguji: ____________________  Tanggal pengujian: ____________________
