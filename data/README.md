# Kamus Data - Peminjaman Buku Perpustakaan

Dataset `peminjaman_buku_clean.csv` berisi **1.200 transaksi peminjaman buku** yang telah dibersihkan dan dipseudonimkan dengan proporsi kelas target **69% tepat waktu** (`0`) dan **31% terlambat** (`1`).

| Nama Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `ID Anggota` | String | Kode anggota perpustakaan yang telah disamarkan (`ID_0001` dst.) |
| `Nama Anggota` | String | Identitas peminjam yang telah disamarkan (`USER_0001` dst.) |
| `Jenis Peminjam` | String | Status peminjam (`Mahasiswa`, `Dosen`, `Staff`) |
| `Kategori Buku` | String | Jenis buku yang dipinjam (`Tekstual`, `Referensi`, `Fiksi`, `Jurnal`) |
| `Jumlah Buku` | Integer | Banyaknya buku yang dipinjam dalam satu transaksi |
| `Tanggal Peminjaman` | Date | Tanggal mulai peminjaman buku (`YYYY-MM-DD`) |
| `Tanggal Pengembalian` | Date | Tanggal buku dikembalikan (`YYYY-MM-DD`) |
| `Lama Keterlambatan (Hari)` | Integer | Jumlah hari keterlambatan pengembalian (`0` jika tepat waktu) |
| `Jarak (km)` | Float / Integer | Jarak tempat tinggal peminjam ke perpustakaan dalam kilometer |
| `Akhir Semester` | Integer | Indikator periode akhir semester (`1` = Ya, `0` = Tidak) |
| `Terlambat` | Integer | Variabel target prediksi (`1` = Terlambat [31%], `0` = Tepat Waktu [69%]) |