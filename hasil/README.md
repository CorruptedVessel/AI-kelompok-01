# Hasil Eksperimen (`hasil/`)

Folder ini berisi keluaran `src/latih_model.py` dan `src/uji_tambahan.py`. **Jangan diedit manual**; jalankan ulang skrip bila ingin memperbarui. Sumber angka tunggal untuk laporan, slide, dan README adalah `metrik_final.json`.

## File yang dihasilkan skrip

| File | Isi | Menjawab |
|---|---|---|
| `metrik_final.json` | Hasil data uji (F1, recall, precision, confusion), tangga perbaikan, audit per jenis dan kategori, koefisien, anggota baru | Semua |
| `tabel_5fold_cv.csv` | Perbandingan 4 model, 5-fold CV pada data latih (rata-rata ± std) | RM 1 |
| `tabel_sebelum_sesudah.csv` | Tangga perbaikan: class weight, `rasio_telat`, GridSearchCV, threshold | RM 1 |
| `tabel_class_weight.csv` | Variasi class weight x target recall | RM 1 |
| `tabel_protokol_jujur.csv` | Estimasi CV dengan threshold nested | RM 1 |
| `tabel_stabilitas_seed.csv` | Stabilitas F1 dan recall antar-seed | RM 1 |
| `tabel_koefisien.csv` | Koefisien Logistic Regression per fitur | RM 2 |
| `tabel_fn_fp_per_jenis.csv` | Recall, FN, FP per jenis anggota | RM 3 |
| `tabel_fn_fp_per_kategori.csv` | Recall, FN, FP per kategori buku | RM 3 |
| `tabel_jarak_km.csv` | Perbandingan dengan dan tanpa `jarak_km` | RM 4 |
| `tabel_anggota_baru.csv` | Kinerja pada transaksi tanpa riwayat | RM 5 |
| `gambar_confusion_matrix.png` | Confusion matrix model final (data uji) | RM 1 |
| `gambar_fn_fp_per_jenis.png` | FN dan FP per jenis anggota | RM 3 |
| `gambar_fn_fp_per_kategori.png` | FN dan FP per kategori buku | RM 3 |

## File lama (bukan keluaran skrip terbaru)

File berikut berasal dari percobaan awal dan **tidak sinkron** dengan model final (misalnya memakai threshold 0,472 atau nama kolom `Jenis Peminjam`). Sebaiknya dihapus sebelum rilis `v1.0` agar tidak membingungkan:

- `analisis_perbaikan_dan_FN_FP.md`
- `analisis_fn_fp_per_jenis.csv`
- `confusion_matrix_terbaik.png`
- `fn_fp_per_jenis.png`

## Cara membaca singkat

- **Recall**: dari transaksi yang benar-benar terlambat, berapa yang tertangkap.
- **FPR (FP rate)**: dari transaksi tepat waktu, berapa yang tetap diberi pengingat.
- **FN**: terlambat tetapi tidak diingatkan. **FP**: diingatkan padahal tepat waktu.
- Angka CV berasal dari data latih; angka "uji" berasal dari data uji yang dipakai sekali di akhir.
