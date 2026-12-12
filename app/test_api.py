import json
from urllib import request, error

def kirim(nama, payload):
    req = request.Request("http://127.0.0.1:5000/predict",
                          data=json.dumps(payload).encode(),
                          headers={"Content-Type": "application/json"})
    try:
        r = request.urlopen(req)
        print(nama, r.status, r.read().decode())
    except error.HTTPError as e:
        print(nama, e.code, e.read().decode())

dasar = dict(id_anggota="A1", jenis_anggota="mahasiswa", kategori_buku="teks",
             jumlah_buku=5, batas_hari=7, riwayat_pinjam=10, riwayat_telat=8,
             akhir_semester=1, jarak_km=5)

kirim("1 berisiko", dasar)
kirim("2 tepat waktu", {**dasar, "jenis_anggota": "dosen", "kategori_buku": "referensi",
      "jumlah_buku": 1, "batas_hari": 14, "riwayat_pinjam": 20, "riwayat_telat": 0,
      "akhir_semester": 0})
kirim("3 anggota baru", {**dasar, "riwayat_pinjam": 0, "riwayat_telat": 0})
kirim("4a jumlah negatif", {**dasar, "jumlah_buku": -2})
kirim("4b jenis kosong", {**dasar, "jenis_anggota": ""})
kirim("5 kategori baru", {**dasar, "kategori_buku": "majalah"})