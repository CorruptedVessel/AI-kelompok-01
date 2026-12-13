# AI-kelompok-01
 
fungsi setiap folder:
- data/: Menyimpan dataset yang sudah dipseudonimkan (peminjaman_buku_clean.csv) dan dokumentasi kamus data (data/README.md). 
- notebooks/: Menyimpan file Jupyter Notebook (.ipynb) untuk eksperimen eksplorasi data, pelatihan 4 model, tuning, dan audit fairness. 
- src/: Menyimpan skrip Python bersih (.py) seperti kode_awal_k1.py dan pipeline pelatihan model final. 
- app/: Menyimpan kode aplikasi web Flask (app.py), folder templates/ untuk tampilan HTML form petugas, dan file model tersimpan (.joblib). 
- docs/: Menyimpan dokumen laporan seperti L1 Project Charter, dokumen desain L2, dan Model Card.

## Cara menjalankan

```bash
pip install -r requirements.txt
python src/latih_model.py     # melatih model, menulis hasil/ dan app/model_terlambat.joblib
python app/app.py             # aplikasi web di http://127.0.0.1:5000/
```

## Tampilan web

Halaman aplikasi: Dashboard (`/`), Cek Risiko Transaksi (`/form`), Riwayat Prediksi (`/halaman/riwayat`), dan Tentang Model & Etika (`/tentang`). Detail endpoint ada di `app/README.md`.

## Sumber dan atribusi

- Kerangka tampilan web memakai aset tema Dataflow (ThemesFlat) di `app/static/`. Periksa lisensinya sebelum publikasi atau pengumpulan; lihat catatan di `app/README.md`.
- Bootstrap (MIT) dan jQuery (MIT) menjadi bagian dari aset tema tersebut.
