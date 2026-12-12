# Perbaikan Model dan Analisis Kesalahan (Kelompok 1)

Sumber angka: 5-fold CV pada data latih (960 transaksi). Data uji belum dipakai.

## Perbandingan empat model (threshold 0,5)

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Baseline | 0,689 | 0,000 | 0,000 | 0,000 |
| Logistic Regression | 0,639 | 0,447 | 0,632 | 0,521 |
| Random Forest | 0,606 | 0,397 | 0,512 | 0,446 |
| MLP | 0,702 | 0,569 | 0,251 | 0,346 |

Logistic Regression dipilih karena F1 dan recall-nya tertinggi. Confusion matrix awal: TP 189, FN 110, FP 237, TN 424.

## Sebelum dan sesudah perbaikan

| Tahap | Precision | Recall | F1 |
|---|---|---|---|
| LogReg tanpa class weight | 0,571 | 0,241 | 0,335 |
| + class_weight balanced | 0,447 | 0,632 | 0,521 |
| + rasio_telat | 0,451 | 0,619 | 0,521 |
| + GridSearchCV (C = 0,01) | 0,468 | 0,632 | 0,537 |
| + threshold 0,472 | 0,441 | 0,712 | 0,544 |

Kenaikan terbesar berasal dari class weight. rasio_telat sendiri hampir tidak mengubah F1. Threshold 0,472 menaikkan recall di atas 0,70, dengan konsekuensi precision turun.

## FN dan FP per jenis anggota (threshold 0,472)

| Jenis | Terlambat asli | FN | FP | Recall | FPR |
|---|---|---|---|---|---|
| Mahasiswa | 239 | 59 | 216 | 0,753 | 0,429 |
| Dosen | 30 | 14 | 26 | 0,533 | 0,271 |
| Staf | 30 | 13 | 28 | 0,567 | 0,459 |

- Selisih recall 0,220, **belum memenuhi** target minimal (maksimal 0,20).
- Selisih FPR 0,188.
- Dosen dan staf masing-masing hanya punya 30 kasus terlambat, sehingga satu kasus menggeser recall sekitar 3 poin persentase.

## Pola kesalahan

| Rata-rata | Terlambat tertangkap (TP) | Terlewat (FN) | Tepat waktu benar (TN) | Salah diingatkan (FP) |
|---|---|---|---|---|
| Jumlah buku | 3,32 | 3,00 | 2,37 | 3,40 |
| Riwayat telat | 5,41 | 2,05 | 2,23 | 4,81 |
| Proporsi akhir semester | 0,50 | 0,22 | 0,15 | 0,44 |
| Jarak (km) | 9,83 | 6,60 | 6,22 | 8,82 |

FN cenderung terlihat "aman": riwayat telat sedikit, bukan akhir semester, dan jarak dekat. FP sebaliknya punya profil mirip peminjam yang terlambat.
