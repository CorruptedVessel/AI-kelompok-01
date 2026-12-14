# Notebook (`notebooks/`)

| File | Isi |
|---|---|
| `01_eksperimen_model.ipynb` | Eksperimen model: perbandingan 4 model (5-fold CV), perbaikan bertahap, dan verifikasi bahwa hasil dapat direproduksi dari `src/latih_model.py` |

## Cara membuka

```bash
python -m pip install jupyter
jupyter notebook notebooks/01_eksperimen_model.ipynb
```

Notebook otomatis berpindah ke folder utama repo dan menambahkan `src/` ke jalur impor. Data dibaca dari `data/peminjaman_buku_clean.csv`.

Angka final laporan **bukan** diambil dari notebook ini, melainkan dari [`hasil/metrik_final.json`](../hasil/metrik_final.json) yang dihasilkan `src/latih_model.py`.
