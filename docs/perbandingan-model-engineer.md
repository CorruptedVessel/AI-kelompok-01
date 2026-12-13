# Perbandingan Dua Kandidat Model Engineer

Dua paket pipeline dibandingkan terhadap `Panduan_Kelompok_1_Prediksi_Keterlambatan_Buku`.
Data identik: `data/peminjaman_buku_clean.csv`, 1.200 baris, 374 terlambat, split 960/240
`random_state=42`. Kedua paket sudah dijalankan ulang dan angkanya tereproduksi.

Kode: `A` = repo ini (`src/latih_model.py`), `B` = paket `model_engineer_k1.zip`
(`src/train_model.py`).

## 1. Angka pada data uji (240 baris, dipakai sekali)

| Indikator | Target minimal | Target baik | A | B |
| :--- | :---: | :---: | :---: | :---: |
| F1 kelas terlambat | ≥ 0,50 | ≥ 0,55 | 0,538 | **0,562** |
| Recall kelas terlambat | ≥ 0,65 (spec §4: ≥ 0,70) | ≥ 0,70 | 0,653 ✗ spec | **0,840** |
| Selisih recall antar-jenis | ≤ 0,20 | ≤ 0,15 | 0,200 (pas batas) | **0,101** |
| Precision | — | — | **0,458** | 0,423 |
| FPR | — | — | **0,352** | 0,521 |
| Transaksi diberi pengingat | — | — | **44,6 %** | 62,1 % |
| FN / FP | — | — | **26 / 58** | 12 / 86 |

B menang di metrik yang dinilai (F1, recall, kesetaraan). A menang di beban kerja
petugas: 86 pengingat tidak perlu vs 58.

## 2. Kenapa bedanya — bukan model, tapi aturan threshold

Rerun pada split identik, pipeline Logistic Regression + `class_weight="balanced"`
(`rasio_telat` di dalam Pipeline):

| Pipeline (aturan threshold dari OOF latih) | thr | Uji F1 | Uji Recall | Selisih recall | Diingatkan |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A, aturan `recall ≥ 0,70` (dipakai sekarang) | 0,476 | 0,538 | 0,653 | 0,250 | 44,6 % |
| A, aturan `recall ≥ 0,72` | 0,411 | 0,556 | 0,827 | 0,086 | 61,7 % |
| B, aturan `recall ≥ 0,72` (dipakai sekarang) | 0,445 | 0,562 | 0,840 | 0,101 | 62,1 % |

Dengan aturan threshold yang sama, A dan B praktis seri. Selisih F1 0,006 dan recall 0,013
berada di dalam noise 240 baris uji (±74 kasus terlambat; satu kasus = 1,4 poin recall).
Artinya: **model A tidak kalah, aturan threshold A yang terlalu konservatif.**

## 3. Yang dilanggar A

`src/latih_model.py` baris 176–178:

```python
best.fit(X, y)                      # X = seluruh 1.200 baris
oof_all = cross_val_predict(best, X, y, cv=cv, ...)
thr_final = pilih_threshold(y, oof_all)
```

Threshold 0,453 dipilih memakai OOF yang **memuat data uji**. Panduan §12:
"Threshold dipilih dari `cross_val_predict` pada **data latih**." B melakukannya benar
(`cross_val_predict` hanya pada `X_train`). Kebocoran ini tidak menaikkan skor A
(0,453 vs 0,477, recall uji sama 0,653), tetapi tetap pelanggaran prosedur yang bisa ditanya
saat presentasi.

## 4. Yang dilanggar B

- `rasio_telat` anggota baru diisi **0,2** "sama dengan kode awal". Terukur pada 36 anggota
  baru (OOF seluruh data): pengisian 0,2 menaikkan recall mereka 0,222 → 0,556 tetapi FPR
  ikut naik 0,148 → 0,556. Artinya 20 dari 36 anggota baru diingatkan, 16 di antaranya tidak
  perlu. Tidak ada tabel khusus anggota baru di paket B, jadi efek ini tidak terdokumentasi.
- Tidak ada analisis stabilitas (seed/spread fold) maupun protokol jujur/nested.
- Threshold B menaikkan FP ke 86/240 (36 % seluruh transaksi). Panduan menyebut FP
  "biaya rendah, tetapi tidak boleh berlebihan" — angka ini perlu dibela eksplisit.

## 5. Putusan

**B lebih sesuai panduan pada butir yang dinilai**, terutama karena recall 0,840 melewati
syarat `recall minimal 0,70` di §4 yang tidak dicapai A (0,653), dan selisih recall antar-jenis
0,101 vs 0,200.

A unggul pada hal yang tidak masuk rubrik tapi menopang presentasi: pipeline data
bangkitkan→bersihkan→latih bisa dijalankan dari nol, eksperimen stabilitas seed, analisis
anggota baru yang jujur, dan anotasi bahwa FN tidak bisa dibedakan dari TN.

## 6. Tindakan yang disarankan

Ambil milik B untuk angka, perbaiki A:

1. Hitung threshold hanya dari OOF `X_train` (buang baris 176–178), lalu simpan model
   final hasil refit seluruh data dengan threshold dari latih.
2. Naikkan `TARGET_RECALL` dari 0,70 ke 0,72 — hasil: F1 0,556, recall 0,827,
   selisih 0,086, semua di atas target "baik".
3. Laporkan konsekuensi beban kerja: 61,7 % transaksi diingatkan, 86 FP.
4. Pertahankan `rasio_telat = 0,0` untuk anggota baru, plus tabel anggota baru, karena
   pengisian 0,2 membuat FPR kelompok itu 0,556.
