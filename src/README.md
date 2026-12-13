# Skrip Python (`src/`)

Semua skrip dijalankan dari **folder utama repo** (bukan dari dalam `src/`).

| Skrip | Fungsi | Masukan | Keluaran |
|---|---|---|---|
| `buat_dataset.py` | Membangkitkan 1.200 transaksi sintetis (kode awal panduan, `seed = 1`) | - | `peminjaman_buku.csv` (ID asli, jangan di-commit) |
| `bersihkan_dataset.py` | Menghapus duplikat, memeriksa nilai kosong, memseudonimkan `id_anggota` | `peminjaman_buku.csv` | `data/peminjaman_buku_clean.csv` |
| `eksplorasi_data.py` | Proporsi terlambat total, per jenis anggota, per kategori buku | `data/peminjaman_buku_clean.csv` | Tabel di layar |
| `fitur.py` | Kontrak fitur model: `tambah_fitur` (membuat `rasio_telat`), `muat_model`, `prediksi`. Dipakai skrip pelatihan dan aplikasi Flask | - | (modul) |
| `latih_model.py` | Pipeline lengkap: 4 model dengan 5-fold CV, tangga perbaikan, GridSearchCV, pemilihan threshold, uji dengan dan tanpa `jarak_km`, koefisien, anggota baru, evaluasi data uji, simpan model | `data/peminjaman_buku_clean.csv` | Seluruh `hasil/` dan `app/model_terlambat.joblib` |
| `uji_tambahan.py` | Variasi class weight terhadap target recall, serta stabilitas F1 dan recall antar-seed (5 seed x 5 fold) | `data/peminjaman_buku_clean.csv` | `hasil/tabel_class_weight.csv`, `hasil/tabel_protokol_jujur.csv`, `hasil/tabel_stabilitas_seed.csv` |

## Urutan menjalankan

```bash
python src/buat_dataset.py
python src/bersihkan_dataset.py
python src/eksplorasi_data.py
python src/latih_model.py
python src/uji_tambahan.py
```

## Aturan yang dijaga skrip pelatihan

- Data dibagi sekali (80% latih, 20% uji, stratified); keputusan model dan threshold diambil dari data latih.
- `OneHotEncoder` dan `StandardScaler` berada di dalam `ColumnTransformer` dalam Pipeline, sehingga di-fit ulang pada tiap fold CV (tanpa kebocoran data).
- Threshold dipilih dari `cross_val_predict` pada data latih dengan syarat recall minimal 0,72 dan F1 tertinggi.
- `id_anggota` tidak dipakai sebagai fitur.
- `fitur.py` harus berada di `src/` karena model `.joblib` merujuk ke fungsi `tambah_fitur` di modul ini; aplikasi Flask menambahkan `src/` ke jalur impor.
