# Keputusan Gabungan: Bagian yang Diambil dari Tiap Pipeline

Menggabungkan dua kandidat Model Engineer menjadi satu pipeline di repo ini. Rincian
perbandingan dan buktinya ada di `perbandingan-model-engineer.md`; dokumen ini mencatat
apa yang diambil, apa yang ditolak, dan alasannya.

Kode: `A` = repo ini, `B` = paket `model_engineer_k1.zip`.

## Yang diambil dari B

| Diambil | Alasan | Di mana sekarang |
| :--- | :--- | :--- |
| Aturan threshold `recall ≥ 0,72` (dari 0,70) | 0,70 tidak memberi cadangan; data uji hanya 240 baris, satu kasus = 1,4 poin recall. 0,72 hasilnya recall 0,827 dan F1 0,556 di uji. | `src/latih_model.py:35` |
| Fitur `rasio_telat` dihitung **di dalam** Pipeline (`FunctionTransformer`) | B melakukannya begini; A menghitungnya sekali sebelum split. Secara teknis row-wise tanpa target jadi bukan kebocoran, tetapi menaruhnya di Pipeline membuat perilaku latih identik dengan perilaku app dan tidak bergantung pada asumsi "aman dihitung global". | `src/latih_model.py:52` |
| `sklearn.__version__` disimpan di artefak model | Versi scikit-learn mempengaruhi hasil unpickle dan angka. B mencatatnya di `model_info.json`. | `src/latih_model.py` blok `joblib.dump` |
| Laporan beban kerja eksplisit (persen transaksi diingatkan) | Panduan menyebut FP "biaya rendah, tetapi tidak boleh berlebihan". Angka 62 % harus disebut, bukan disembunyikan. | `README.md`, `hasil/analisis_perbaikan_dan_fn_fp.md` |

## Yang ditolak dari B

| Ditolak | Alasan |
| :--- | :--- |
| `rasio_telat = 0,2` untuk anggota baru | Terukur pada 36 anggota baru: 0,0 → recall 0,222/FPR 0,148; 0,2 → recall 0,556/FPR 0,556. Recall naik tapi 20 dari 36 diingatkan, 16 tidak perlu. Repo ini tetap memakai 0,0. |
| Model disimpan sebagai objek Pipeline lepas | Repo ini menyimpan dict (`pipeline` + `threshold` + `fitur_masuk`), sehingga aplikasi tidak perlu file kedua untuk tahu threshold-nya. |
| Memakai `rasio_telat = 0,2` pada pemilihan threshold | Ambang batas kelompok kecil tidak boleh dipilih dari 36 transaksi; repo ini memakai 0,0. |

## Yang dipertahankan dari A

| Dipertahankan | Nilai |
| :--- | :--- |
| Pipeline lengkap bisa dijalankan dari nol | `buat_dataset` → `bersihkan_dataset` → `latih_model` → `uji_tambahan`, tanpa file di luar repo. |
| Threshold hanya dari OOF data latih | Sesuai panduan §12. Versi sebelumnya melanggar ini (lihat `perbandingan-model-engineer.md` §3). |
| Tabel khusus anggota baru | `hasil/tabel_anggota_baru.csv` — B tidak punya, padahal skenario uji 3 memintanya. |
| Stabilitas antar-seed dan protokol jujur | `tabel_stabilitas_seed.csv`, `tabel_protokol_jujur.csv` — B tidak punya. |
| Profil FN/FP dan analisis "FN tak terbedakan dari TN" | Bahan tanya jawab yang kuat; angkanya konsisten dengan CSV. |
| Uji `jarak_km` dua kondisi | Kedua kondisi memakai aturan threshold yang sama, jadi perbandingannya sah. |

## Hasil gabungan (data uji, 240 transaksi)

| Metrik | Target min | Target baik | Sebelum | Sesudah gabungan |
| :--- | :---: | :---: | ---: | ---: |
| F1 | 0,50 | 0,55 | 0,538 | **0,556** |
| Recall | 0,65 | 0,70 | 0,653 | **0,827** |
| Selisih recall antar-jenis (OOF) | 0,20 | 0,15 | 0,200 | **0,183** |
| FPR | — | — | 0,352 | 0,521 |
| Transaksi diingatkan | — | — | 44,6 % | 62,1 % |
| FN / FP | — | — | 26 / 58 | 13 / 86 |

Ketiga indikator rubrik lolos. Pertukarannya: 28 pengingat tidak perlu lebih banyak
(58 → 86) dan FPR naik 0,169. Itu konsekuensi langsung dari aturan recall 0,72, bukan cacat.

## Cacat yang masih ada

1. **Selisih recall 0,183 belum "baik"** (butuh ≤ 0,15). Penyebab: dosen hanya 34 kasus
   terlambat, satu kasus = 2,9 poin recall. Tidak bisa diperbaiki tanpa data tambahan.
2. **Anggota baru tetap lemah** — recall 0,333 pada 36 transaksi. Sudah didokumentasikan
   sebagai keterbatasan; rekomendasi aturan manual untuk `riwayat_pinjam = 0`.
3. **RF dan MLP tidak ikut dituning.** Panduan §4 hanya meminta perbandingan keempat model,
   bukan tuning semuanya; menyetel RF/MLP cuma menambah waktu tanpa mengubah model terpilih
   (grid LR sudah menang). Dicatat sebagai batasan cakupan, bukan kelalaian.
