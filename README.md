# Prediksi Keterlambatan Pengembalian Buku Perpustakaan

Proyek Kelompok 1, mata kuliah **Artificial Intelligence**, S1 Informatika, Fakultas Teknik, Universitas Negeri Padang (dosen: Dr. Yeka Hendriyani, S.Kom., M.Kom).

Sistem memprediksi **transaksi peminjaman yang berisiko terlambat dikembalikan**, sehingga petugas sirkulasi dapat mengirim pengingat lebih awal. Keputusan yang dibantu AI hanya satu: *siapa yang diberi pengingat*. Skor risiko **tidak boleh** dipakai untuk denda, pemblokiran, atau penilaian kedisiplinan anggota.

- Jenis tugas: klasifikasi biner (kelas positif = terlambat)
- Metrik utama: F1-score dengan recall minimal 0,70
- Model akhir: Logistic Regression (class weight seimbang) dalam Pipeline dengan `ColumnTransformer`
- Tag rilis: `v1.0` (dibuat setelah semua dokumen final)

## Anggota dan peran

| Peran | Nama | Akun GitHub |
|---|---|---|
| Ketua / PM | Muhammad Harish Gautama | CorruptedVessel |
| Data Engineer | Husnul Zidan | husnulzidan |
| Model Engineer |  Jefri Badriyanto Saputra / Arif Fadillah | ShoyoJee / ilahh |
| App / Integration Engineer | Harya Elvina | haryaelvina-boop |
| QA & Ethics Officer | Salwa Rachelia | salwarachelia |

## Video Demo
https://drive.google.com/drive/folders/1mgKLzmFovzu6d3WOnF7FYzcRsmqfNnHf?usp=sharing

## Hasil utama (data uji, 240 transaksi, dipakai satu kali)

| Indikator | Hasil | Target panduan |
|---|---|---|
| F1 kelas terlambat | **0,556** | minimal 0,50, baik 0,55, sangat baik 0,60 |
| Recall kelas terlambat | **0,827** | minimal 0,65, baik 0,70, sangat baik 0,75 |
| Precision | 0,419 | tidak ditargetkan |
| Selisih recall antar-jenis anggota | 0,183 | minimal 0,20, baik 0,15, sangat baik 0,10 |
| Threshold keputusan | 0,411 | dipilih dari data latih (`cross_val_predict`) |

Konsekuensi: pada threshold ini **61,7% transaksi menerima pengingat** (62 tepat sasaran, 86 pengingat yang tidak perlu). Ini harga dari recall tinggi. Sumber angka tunggal: [`hasil/metrik_final.json`](hasil/metrik_final.json).

### Jawaban singkat rumusan masalah

1. **Optimasi performa.** Pada data uji, recall naik dari 0,280 (tanpa class weight, threshold 0,50) menjadi 0,600 (class weight), 0,627 (+ `rasio_telat`), lalu 0,827 (+ threshold 0,411). F1 naik dari 0,408 menjadi 0,556. Class weight dan threshold memberi dampak terbesar, sedangkan `rasio_telat` dan GridSearchCV hampir tidak menambah. F1 stabil antar-seed (std 0,003).
2. **Fitur dominan.** Koefisien terbesar: `rasio_telat` (0,358), `jumlah_buku` (0,297), `akhir_semester` (0,273). Pola ini mengikuti rumus pembangkit data sintetis, sehingga belum tentu berlaku di perpustakaan nyata.
3. **Keadilan.** Recall mahasiswa 0,859, dosen 0,676, staf 0,735 (selisih 0,183). FPR mahasiswa 0,601 dan dosen 0,405 (selisih 0,196), artinya mahasiswa lebih sering menerima pengingat yang tidak perlu. Kelompok dosen dan staf kecil (sekitar 34 kasus terlambat masing-masing), jadi angkanya tidak stabil.
4. **Fitur `jarak_km`.** Tanpa fitur ini, data uji menghasilkan F1 0,546 dan recall 0,707, masih memenuhi F1 ≥ 0,50 dan recall ≥ 0,70, tetapi recall turun dari 0,827. Fitur ini berpotensi menjadi proksi kondisi sosial-ekonomi dan dapat dihapus tanpa melanggar target.
5. **Anggota baru.** Ada 36 transaksi tanpa riwayat (9 terlambat). Model menangkap 3 dari 9 (recall 0,333, FPR 0,370). Nilai default `rasio_telat` untuk anggota baru adalah 0,0. Jumlah sampel kecil, sehingga aplikasi menampilkan peringatan untuk kasus ini.

## Struktur repository

```
AI-kelompok-01/
├── README.md              # dokumen ini
├── requirements.txt       # paket Python
├── .env.example           # contoh format salt (isi asli ada di .env, tidak di-commit)
├── .gitignore
├── data/                  # dataset bersih dan kamus data
├── src/                   # skrip data dan model
├── notebooks/             # notebook eksperimen
├── app/                   # aplikasi web Flask, template, aset, model .joblib
├── hasil/                 # tabel, grafik, dan metrik hasil eksperimen
└── docs/                  # Project Charter, model card, audit fairness, skenario uji
```

Penjelasan tiap folder ada di README masing-masing.

## Cara menjalankan

Semua perintah dijalankan dari **folder utama repo**.

```bash
# 1. Pasang paket
python -m pip install -r requirements.txt

# 2. (Opsional) bangkitkan dan bersihkan data dari awal
python src/buat_dataset.py        # menulis peminjaman_buku.csv (ID asli, jangan di-commit)
python src/bersihkan_dataset.py   # menulis data/peminjaman_buku_clean.csv (ID dipseudonimkan)

# 3. Latih model dan hasilkan seluruh tabel di hasil/
python src/latih_model.py         # menulis hasil/ dan app/model_terlambat.joblib
python src/uji_tambahan.py        # class weight x target recall, stabilitas antar-seed

# 4. Jalankan aplikasi web
python app/app.py                 # buka http://127.0.0.1:5000/
```

`data/peminjaman_buku_clean.csv` dan `app/model_terlambat.joblib` sudah ada di repo, sehingga langkah 2 dan 3 boleh dilewati bila hanya ingin menjalankan aplikasi. Jika muncul `No module named 'flask'`, jalankan lagi langkah 1 dengan Python yang sama.

## Aplikasi web

| Alamat | Fungsi |
|---|---|
| `/` | Dashboard hasil model dan audit keadilan |
| `/form` | Form petugas: cek risiko satu transaksi, tombol "Kirim pengingat" aktif hanya untuk transaksi berisiko |
| `/halaman/riwayat` | Tabel 20 prediksi terakhir |
| `/tentang` | Ringkasan model, batas penggunaan, keterbatasan |
| `POST /predict` | API prediksi (HTTP 400 untuk input tidak valid) |
| `GET /riwayat` | API 20 prediksi terakhir dari log SQLite |

Detail ada di [`app/README.md`](app/README.md).

## Etika dan privasi

- Skor risiko hanya untuk **pengingat**, bukan denda otomatis, pemblokiran, atau penilaian kedisiplinan.
- `id_anggota` dipseudonimkan dan **tidak dipakai sebagai fitur** model. Data dalam repo bersifat sintetis.
- Audit recall dan FPR per jenis anggota ada di [`docs/audit-fairness.md`](docs/audit-fairness.md) dan model card di [`docs/model-card.md`](docs/model-card.md).
- Salt rahasia disimpan di `.env` yang tidak ikut ter-commit.

## Keterbatasan

- Data sintetis; hasil pada data perpustakaan nyata dapat berbeda.
- Precision rendah (0,419) sebagai konsekuensi recall tinggi; sebagian besar pengingat yang dikirim sebenarnya tidak diperlukan.
- Kelompok dosen, staf, dan anggota baru berjumlah kecil sehingga metriknya tidak stabil.

## Tautan

- Video demo: (isi tautan)
- Laporan teknis dan slide: dikumpulkan melalui LMS

## Sumber dan atribusi

- Kode awal pembangkit data: panduan proyek Kelompok 1 (`src/buat_dataset.py`).
- Kerangka tampilan web memakai aset tema **Dataflow** (ThemesFlat) di `app/static/`. Pastikan lisensinya sesuai sebelum publikasi atau pengumpulan; lihat catatan di [`app/README.md`](app/README.md). Bootstrap dan jQuery (MIT) merupakan bagian dari aset tersebut.
- Pustaka: scikit-learn, pandas, NumPy, Matplotlib, joblib, Flask.
