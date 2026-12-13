# Aplikasi Web Petugas Sirkulasi (Flask)

Antarmuka web untuk memprediksi transaksi peminjaman yang berisiko terlambat, sehingga petugas dapat mengirim pengingat lebih awal.

## Cara menjalankan

Dari **folder utama repo**:

```bash
pip install -r requirements.txt
python app/app.py
```

Lalu buka `http://127.0.0.1:5000/`.

## Halaman dan endpoint

| Alamat | Fungsi |
|---|---|
| `/` | Dashboard: hasil data uji, audit per jenis anggota, anggota baru (dibaca dari `hasil/metrik_final.json`) |
| `/form` | Form petugas: cek risiko satu transaksi, tombol "Kirim pengingat" aktif hanya untuk transaksi berisiko |
| `/halaman/riwayat` | Tabel 20 prediksi terakhir |
| `/tentang` | Ringkasan model, batas penggunaan, dan keterbatasan |
| `POST /predict` | API: input satu transaksi (JSON), keluaran probabilitas dan label. Input tidak valid menghasilkan HTTP 400 |
| `GET /riwayat` | API: 20 prediksi terakhir dari log SQLite (JSON) |

## Isi folder

```
app/
├── app.py                  # Flask: route halaman dan API
├── model_terlambat.joblib  # model final + threshold (dibuat oleh src/latih_model.py)
├── templates/              # base.html, dashboard.html, form.html, riwayat.html, tentang.html
├── static/
│   ├── css/kelompok1.css   # gaya khusus aplikasi ini
│   └── css, js, font, icon, images/   # aset tema Dataflow (lihat atribusi)
└── test_api.py
```

## Atribusi tampilan

Kerangka tampilan (CSS, ikon, dan skrip menu) berasal dari tema **Dataflow - Admin Dashboard HTML Template** oleh ThemesFlat. Pastikan penggunaan tema ini sesuai lisensinya sebelum repo dipublikasikan atau dikumpulkan. Jika lisensi tidak jelas, hapus folder `static/css/` (kecuali `kelompok1.css`), `static/js/`, `static/font/`, `static/icon/`, lalu ganti dengan Bootstrap 5 (lisensi MIT). Template HTML di folder `templates/` memakai nama kelas tema dan hanya perlu penyesuaian gaya.

Skor risiko hanya untuk pengingat, **bukan** untuk denda, pemblokiran, atau penilaian kedisiplinan anggota.
