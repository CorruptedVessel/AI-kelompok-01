# Audit Fairness Model

## 1. Tujuan Audit

Audit fairness dilakukan untuk mengetahui apakah model prediksi keterlambatan pengembalian buku memberikan hasil yang adil bagi setiap jenis anggota perpustakaan.

Pengujian dilakukan dengan membandingkan performa model pada tiga kelompok anggota, yaitu mahasiswa, dosen, dan staf.

## 2. Kelompok yang Diaudit

| No. | Jenis Anggota | Keterangan                               |
| --- | ------------- | ---------------------------------------- |
| 1   | Mahasiswa     | Anggota perpustakaan berstatus mahasiswa |
| 2   | Dosen         | Anggota perpustakaan berstatus dosen     |
| 3   | Staf          | Anggota perpustakaan berstatus staf      |

## 3. Indikator Audit

Audit dilakukan menggunakan beberapa indikator berikut:

- **Recall:** Mengukur kemampuan model mengenali anggota yang benar-benar terlambat mengembalikan buku.
- **False Positive Rate (FPR):** Mengukur proporsi anggota yang sebenarnya tidak terlambat, tetapi diprediksi terlambat.
- **False Negative (FN):** Jumlah anggota yang sebenarnya terlambat, tetapi diprediksi tidak terlambat.
- **False Positive (FP):** Jumlah anggota yang sebenarnya tidak terlambat, tetapi diprediksi terlambat.

## 4. Tabel Hasil Audit

Hasil audit akan diisi setelah model final dan data pengujian tersedia.

| Jenis Anggota |         Recall |            FPR |             FN |             FP |
| ------------- | -------------: | -------------: | -------------: | -------------: |
| Mahasiswa     | Belum dihitung | Belum dihitung | Belum dihitung | Belum dihitung |
| Dosen         | Belum dihitung | Belum dihitung | Belum dihitung | Belum dihitung |
| Staf          | Belum dihitung | Belum dihitung | Belum dihitung | Belum dihitung |

## 5. Pemeriksaan Keadilan

Berdasarkan Project Charter, target pemeriksaan fairness adalah:

- Selisih Recall antarkelompok anggota maksimal 0,20 untuk target minimum.
- Selisih Recall antarkelompok anggota maksimal 0,15 untuk target yang baik.
- Perbedaan FPR antarkelompok juga perlu diperhatikan agar tidak ada kelompok yang terlalu sering menerima prediksi terlambat yang keliru.

Selisih Recall dihitung dari nilai Recall tertinggi dikurangi nilai Recall terendah di antara kelompok anggota.

## 6. Pemeriksaan Fitur Jarak

Fitur `jarak_km` perlu diperiksa karena jarak tempat tinggal ke perpustakaan berpotensi menjadi indikator tidak langsung kondisi sosial ekonomi anggota.

Oleh karena itu, performa model perlu dibandingkan dalam dua kondisi:

1. Model menggunakan fitur `jarak_km`.
2. Model tanpa menggunakan fitur `jarak_km`.

Hasil perbandingan digunakan untuk mengetahui apakah penggunaan fitur tersebut memengaruhi performa dan keadilan model.

## 7. Kesimpulan Audit

Kesimpulan audit fairness akan ditulis setelah seluruh hasil pengujian diperoleh. Audit ini bertujuan memastikan bahwa model tidak memberikan dampak yang merugikan kelompok anggota tertentu.

Prediksi model hanya digunakan sebagai dasar pemberian pengingat awal, bukan untuk memberikan denda, memblokir keanggotaan, atau menilai kedisiplinan anggota.
