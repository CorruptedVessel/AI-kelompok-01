# Data

## Isi folder

| File | Keterangan |
|---|---|
| `peminjaman_buku_clean.csv` | Dataset akhir: 1.200 transaksi, `id_anggota` sudah dipseudonimkan |
| `README.md` | Kamus data (dokumen ini) |

Data **sintetis**, dibangkitkan oleh `src/buat_dataset.py` (kode awal panduan, `seed = 1`), lalu dibersihkan dan dipseudonimkan oleh `src/bersihkan_dataset.py`. Berkas mentah berisi ID asli (`peminjaman_buku.csv`) tidak boleh di-commit.

## Ringkasan

- Jumlah transaksi: 1.200, tanpa duplikat dan tanpa nilai kosong
- Proporsi terlambat: **31,2%** (kelas 1), tepat waktu 68,8% (kelas 0)
- Transaksi tanpa riwayat (`riwayat_pinjam = 0`): 36

## Kamus data

| Kolom | Tipe | Keterangan | Dipakai model? |
|---|---|---|---|
| `id_anggota` | teks | Identitas anggota yang dipseudonimkan (`PID_` + 8 karakter hash) | **Tidak** |
| `jenis_anggota` | kategori | `mahasiswa`, `dosen`, `staf`; juga dipakai untuk audit keadilan | Ya |
| `kategori_buku` | kategori | `teks`, `referensi`, `fiksi`, `jurnal` | Ya |
| `jumlah_buku` | integer | Jumlah buku dalam satu transaksi (1 sampai 5) | Ya |
| `batas_hari` | integer | Lama pinjam yang diizinkan: 7 hari mahasiswa, 14 hari dosen dan staf | Ya |
| `riwayat_pinjam` | integer | Jumlah peminjaman sebelumnya (0 sampai 29) | Ya |
| `riwayat_telat` | integer | Jumlah keterlambatan sebelumnya (0 sampai 22) | Ya |
| `akhir_semester` | 0/1 | 1 bila transaksi menjelang ujian akhir | Ya |
| `jarak_km` | desimal | Jarak tempat tinggal ke kampus (0,3 sampai 39,0 km) | Ya (diuji dengan dan tanpa) |
| `terlambat` | 0/1 | **Label**: 1 = buku dikembalikan melewati batas | Target |

### Fitur turunan (tidak ada di CSV)

`rasio_telat = riwayat_telat / riwayat_pinjam`, dihitung **di dalam pipeline** (`src/fitur.py`). Bila `riwayat_pinjam = 0` (anggota baru), nilainya diganti default **0,0**, sehingga tidak terjadi pembagian dengan nol.

## Gambaran distribusi

| Kelompok | Jumlah | Proporsi terlambat |
|---|---|---|
| Mahasiswa | 940 | 32,6% |
| Dosen | 150 | 22,7% |
| Staf | 110 | 30,9% |
| Teks | 619 | 33,9% |
| Referensi | 256 | 30,1% |
| Jurnal | 115 | 31,3% |
| Fiksi | 210 | 24,3% |
| Akhir semester = ya | - | 41,9% (tidak: 26,5%) |

Eksplorasi lengkap dijalankan dengan `python src/eksplorasi_data.py`.

## Privasi dan pseudonimisasi

- Kolom nama anggota tidak ada dalam dataset.
- `id_anggota` diganti dengan hash SHA-256 yang dipotong (`PID_xxxxxxxx`). Karena dataset ini sintetis, pseudonimisasi bersifat demonstrasi. Untuk data perpustakaan sungguhan, gunakan HMAC dengan salt rahasia dari `.env` (lihat `.env.example`), dan jangan unggah data asli.
- `id_anggota` tidak dipakai sebagai fitur model.

## Catatan kualitas data

- Tidak ada kolom yang diketahui setelah buku dikembalikan (seperti tanggal pengembalian atau lama keterlambatan), sehingga tidak ada kebocoran label.
- Kelompok dosen dan staf kecil, dan transaksi anggota baru hanya 36, sehingga metrik per kelompok tidak stabil.
