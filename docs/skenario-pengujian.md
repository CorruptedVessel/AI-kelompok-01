# Skenario Pengujian Aplikasi

## 1. Tujuan Pengujian

Pengujian dilakukan untuk memastikan bahwa Sistem Prediksi Keterlambatan Pengembalian Buku Perpustakaan dapat menerima masukan pengguna, menghasilkan prediksi, menangani masukan yang tidak valid, serta menyimpan riwayat prediksi dengan baik.

## 2. Skenario Pengujian

### Pengujian 1 — Anggota dengan Risiko Keterlambatan Tinggi

- **Kondisi:** Anggota berjenis mahasiswa, meminjam 5 buku teks, berada pada akhir semester, dan memiliki riwayat keterlambatan 8 dari 10 peminjaman sebelumnya.
- **Tujuan:** Menguji kemampuan sistem mengenali anggota dengan risiko keterlambatan tinggi.
- **Hasil yang diharapkan:** Sistem menghasilkan prediksi terlambat dengan probabilitas yang relatif tinggi dan tombol pengingat aktif.

### Pengujian 2 — Anggota dengan Risiko Keterlambatan Rendah

- **Kondisi:** Anggota berjenis dosen, meminjam 1 buku referensi, dan tidak memiliki riwayat keterlambatan dari 20 peminjaman sebelumnya.
- **Tujuan:** Menguji kemampuan sistem mengenali anggota dengan risiko keterlambatan rendah.
- **Hasil yang diharapkan:** Sistem dapat menghasilkan prediksi tidak terlambat.

### Pengujian 3 — Anggota Baru

- **Kondisi:** Anggota belum memiliki riwayat peminjaman (`riwayat_pinjam = 0`).
- **Tujuan:** Memastikan sistem dapat menangani anggota yang belum mempunyai riwayat transaksi.
- **Hasil yang diharapkan:** Sistem tetap menghasilkan prediksi tanpa mengalami kesalahan perhitungan, seperti pembagian dengan nol.

### Pengujian 4 — Masukan Tidak Valid

- **Kondisi:** Pengguna memasukkan jumlah buku bernilai negatif (`jumlah_buku = -2`) atau tidak mengisi jenis anggota.
- **Tujuan:** Menguji validasi masukan pada aplikasi.
- **Hasil yang diharapkan:** Sistem menolak masukan yang tidak valid dan memberikan pesan kesalahan yang jelas dengan respons HTTP 400.

### Pengujian 5 — Kategori Buku Baru

- **Kondisi:** Pengguna memasukkan kategori buku yang belum pernah ditemukan pada data pelatihan, misalnya `majalah`.
- **Tujuan:** Memastikan sistem dapat menangani kategori baru.
- **Hasil yang diharapkan:** Sistem tidak mengalami crash dan tetap dapat memproses prediksi menggunakan penanganan kategori yang belum dikenal (`handle_unknown`).

### Pengujian 6 — Penyimpanan Riwayat Prediksi

- **Kondisi:** Pengguna mengirimkan lima permintaan prediksi secara berurutan.
- **Tujuan:** Memastikan setiap permintaan prediksi tersimpan dalam basis data.
- **Hasil yang diharapkan:** Lima permintaan tersimpan sebagai lima baris data dan dapat ditampilkan melalui endpoint `/riwayat`.

## 3. Tabel Rekapitulasi Pengujian

| No. | Skenario                    | Hasil yang Diharapkan                         | Hasil Aktual                                                                       | Status       |
| --- | --------------------------- | --------------------------------------------- | ---------------------------------------------------------------------------------- | ------------ |
| 1   | Risiko keterlambatan tinggi | Prediksi terlambat dengan probabilitas tinggi | HTTP 200, probabilitas 0,90, label Terlambat                                       | Lulus        |
| 2   | Risiko keterlambatan rendah | Prediksi tidak terlambat                      | HTTP 200, probabilitas 0,10, label Tidak terlambat                                 | Lulus        |
| 3   | Anggota baru                | Prediksi tanpa kesalahan pembagian nol        | HTTP 200, probabilitas 0,63, prediksi berhasil                                     | Lulus teknis |
| 4   | Masukan tidak valid         | Ditolak dengan pesan kesalahan                | Kedua input ditolak dengan HTTP 400 dan pesan kesalahan                            | Lulus        |
| 5   | Kategori buku baru          | Sistem tetap memproses prediksi               | HTTP 200, prediksi berhasil dan peringatan kategori tidak dikenal ditampilkan      | Lulus        |
| 6   | Penyimpanan riwayat         | Lima permintaan valid tersimpan               | Lima permintaan dengan ID QA01 berhasil tersimpan dan ditampilkan melalui /riwayat | lulus        |

## 4. Catatan

Pengujian dilakukan menggunakan aplikasi Flask dengan fungsi model tiruan (model_tiruan). Oleh karena itu, hasil probabilitas yang diperoleh belum mencerminkan performa model machine learning final.

Hasil pengujian menunjukkan bahwa aplikasi dapat menangani prediksi, validasi input, kategori buku baru, serta penyimpanan dan pengambilan riwayat prediksi.

Pada pengujian persistensi, lima permintaan valid dengan ID anggota QA01 berhasil diproses menggunakan HTTP 200. Kelima data tersebut tersimpan dalam basis data SQLite dan dapat ditampilkan melalui endpoint /riwayat.

Dengan demikian, keenam skenario pengujian API telah diuji sesuai tujuan teknisnya. Evaluasi akurasi model dan pengujian lanjutan tetap diperlukan setelah model machine learning final diintegrasikan.
