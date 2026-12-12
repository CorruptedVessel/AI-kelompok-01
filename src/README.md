# Kamus Data - Peminjaman Buku Perpustakaan

Dataset `peminjaman_buku_clean.csv` berisi **1.200 transaksi peminjaman buku** yang dibangkitkan dari `src/kode_awal_k1.py`, telah divalidasi bebas duplikat dan nilai kosong, serta dipseudonimkan pada kolom identitas peminjam.

| Nama Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `id_anggota` | String | Identitas anggota yang udah dipseudonimkan (`PID_xxxxxxxx`) |
| `jenis_anggota` | String | Status peminjam (`mahasiswa`, `dosen`, `staf`) |
| `kategori_buku` | String | Jenis buku yang dipinjam (`teks`, `referensi`, `fiksi`, `jurnal`) |
| `jumlah_buku` | Integer | Banyaknya buku yang dipinjam dalam satu transaksi (`1`–`5`) |
| `batas_hari` | Integer | Durasi maksimal peminjaman dalam hari (`7` untuk mahasiswa, `14` untuk dosen/staf) |
| `riwayat_pinjam` | Integer | Total riwayat peminjaman anggota sebelumnya |
| `riwayat_telat` | Integer | Jumlah riwayat keterlambatan anggota sebelumnya |
| `akhir_semester` | Integer | Indikator periode akhir semester (`1` = Ya, `0` = Tidak) |
| `jarak_km` | Float | Jarak tempat tinggal peminjam ke perpustakaan dalam kilometer |
| `terlambat` | Integer | Variabel target prediksi (`1` = Terlambat, `0` = Tepat Waktu) |