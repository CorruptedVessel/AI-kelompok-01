from datetime import datetime
from flask import Flask, jsonify, request, render_template
import sqlite3

app = Flask(__name__)

DB_NAME = "database_buku.db"
THRESHOLD = 0.5
JENIS_VALID = {"mahasiswa", "dosen", "staf"}
KATEGORI_DIKENAL = {"teks", "referensi", "fiksi", "jurnal"}
FITUR_WAJIB = [
    "id_anggota", "jenis_anggota", "kategori_buku", "jumlah_buku",
    "batas_hari", "riwayat_pinjam", "riwayat_telat",
    "akhir_semester", "jarak_km",
]


def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS riwayat_prediksi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_anggota TEXT,
            jenis_anggota TEXT,
            kategori_buku TEXT,
            kategori_dikenal INTEGER,
            jumlah_buku INTEGER,
            batas_hari INTEGER,
            riwayat_pinjam INTEGER,
            riwayat_telat INTEGER,
            akhir_semester INTEGER,
            jarak_km REAL,
            probabilitas REAL,
            terlambat INTEGER,
            waktu_prediksi TEXT
        )
    """)
    conn.commit()
    conn.close()


init_db()


def is_angka(x):
    # bool (True/False) di Python juga dianggap int, jadi kita tolak
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def validasi(data):
    """Mengembalikan daftar pesan error (kosong = valid)."""
    errors = []
    kurang = [f for f in FITUR_WAJIB if f not in data]
    if kurang:
        return [f"Kolom wajib belum diisi: {', '.join(kurang)}"]

    for f in ["id_anggota", "jenis_anggota", "kategori_buku"]:
        if not isinstance(data[f], str) or not data[f].strip():
            errors.append(f"'{f}' tidak boleh kosong.")

    if isinstance(data["jenis_anggota"], str) and data["jenis_anggota"].strip() \
            and data["jenis_anggota"] not in JENIS_VALID:
        errors.append("'jenis_anggota' harus mahasiswa, dosen, atau staf.")

    for f in ["jumlah_buku", "batas_hari", "riwayat_pinjam",
              "riwayat_telat", "akhir_semester", "jarak_km"]:
        if not is_angka(data[f]):
            errors.append(f"'{f}' harus berupa angka.")
    if errors:
        return errors

    if not (1 <= data["jumlah_buku"] <= 5):
        errors.append("'jumlah_buku' harus antara 1 sampai 5.")
    if data["batas_hari"] <= 0:
        errors.append("'batas_hari' harus lebih dari 0.")
    if data["riwayat_pinjam"] < 0 or data["riwayat_telat"] < 0:
        errors.append("'riwayat_pinjam' dan 'riwayat_telat' tidak boleh negatif.")
    if data["riwayat_telat"] > data["riwayat_pinjam"]:
        errors.append("'riwayat_telat' tidak boleh lebih besar dari 'riwayat_pinjam'.")
    if data["akhir_semester"] not in (0, 1):
        errors.append("'akhir_semester' harus 0 atau 1.")
    if data["jarak_km"] < 0:
        errors.append("'jarak_km' tidak boleh negatif.")
    return errors


def model_tiruan(d):
    """Pengganti sementara. Nanti diganti model .joblib asli."""
    if d["riwayat_pinjam"] > 0:
        rasio = d["riwayat_telat"] / d["riwayat_pinjam"]
    else:
        rasio = 0.2  # anggota baru: tidak ada pembagian nol
    p = (0.10 + 0.45 * rasio + 0.06 * (d["jumlah_buku"] - 1)
         + 0.20 * d["akhir_semester"])
    return min(p, 0.95)


@app.route("/")
def home():
    return "Halo, Aplikasi Prediksi Keterlambatan Buku Siap! Buka /form untuk form petugas."


@app.route("/form")
def form():
    return render_template("form.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Kirim data JSON dengan Content-Type: application/json"}), 400

    errors = validasi(data)
    if errors:
        return jsonify({"error": "Input tidak valid", "detail": errors}), 400

    kategori_dikenal = data["kategori_buku"] in KATEGORI_DIKENAL
    probabilitas = round(model_tiruan(data), 3)
    terlambat = 1 if probabilitas >= THRESHOLD else 0
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        conn = sqlite3.connect(DB_NAME)
        conn.execute("""
            INSERT INTO riwayat_prediksi (
                id_anggota, jenis_anggota, kategori_buku, kategori_dikenal,
                jumlah_buku, batas_hari, riwayat_pinjam, riwayat_telat,
                akhir_semester, jarak_km, probabilitas, terlambat, waktu_prediksi
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (data["id_anggota"], data["jenis_anggota"], data["kategori_buku"],
              int(kategori_dikenal), data["jumlah_buku"], data["batas_hari"],
              data["riwayat_pinjam"], data["riwayat_telat"],
              data["akhir_semester"], data["jarak_km"],
              probabilitas, terlambat, waktu))
        conn.commit()
        conn.close()
    except Exception as e:
        return jsonify({"error": "Gagal menyimpan ke database", "detail": str(e)}), 500

    hasil = {
        "probabilitas_terlambat": probabilitas,
        "terlambat": terlambat,
        "label": "Terlambat" if terlambat else "Tidak terlambat",
        "kategori_dikenal": kategori_dikenal,
        "waktu_prediksi": waktu,
    }
    if not kategori_dikenal:
        hasil["peringatan"] = "Kategori buku baru, tidak dikenal model."
    return jsonify(hasil), 200


@app.route("/riwayat", methods=["GET"])
def riwayat():
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM riwayat_prediksi ORDER BY id DESC LIMIT 20"
        ).fetchall()
        conn.close()
        return jsonify({"jumlah": len(rows), "data": [dict(r) for r in rows]}), 200
    except Exception as e:
        return jsonify({"error": "Gagal mengambil riwayat", "detail": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)