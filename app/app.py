import json
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

from flask import Flask, jsonify, request, render_template

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))      # supaya modul `fitur` ditemukan saat joblib.load
from fitur import muat_model, prediksi     # noqa: E402

app = Flask(__name__)

DB_NAME = "database_buku.db"
PAKET = muat_model(str(ROOT / "app" / "model_terlambat.joblib"))
THRESHOLD = PAKET["threshold"]
PATH_METRIK = ROOT / "hasil" / "metrik_final.json"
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


def muat_metrik():
    """Membaca hasil/metrik_final.json (sumber angka tunggal) untuk halaman dashboard."""
    try:
        return json.loads(PATH_METRIK.read_text(encoding="utf8"))
    except (OSError, ValueError):
        return None


def tingkat(nilai, batas, lebih_besar_lebih_baik=True):
    """batas = (minimal, baik, sangat_baik) sesuai tabel target di panduan."""
    ok = (lambda n, b: n >= b) if lebih_besar_lebih_baik else (lambda n, b: n <= b)
    if ok(nilai, batas[2]):
        return "Sangat baik"
    if ok(nilai, batas[1]):
        return "Baik"
    if ok(nilai, batas[0]):
        return "Minimal"
    return "Belum memenuhi"


@app.route("/")
def home():
    m = muat_metrik()
    ringkas = None
    if m:
        u = m["uji_akhir"]
        total = u["tp"] + u["fn"] + u["fp"] + u["tn"]
        rec = [j["Recall"] for j in m["per_jenis"]]
        fpr = [j["FP rate"] for j in m["per_jenis"]]
        ringkas = {
            "pct_diingatkan": round(100 * (u["tp"] + u["fp"]) / total, 1),
            "selisih_fpr": round(max(fpr) - min(fpr), 3),
            "status_f1": tingkat(u["f1"], (0.50, 0.55, 0.60)),
            "status_recall": tingkat(u["recall"], (0.65, 0.70, 0.75)),
            "status_selisih": tingkat(m["selisih_recall"], (0.20, 0.15, 0.10), False),
            "baru": next((x for x in m["anggota_baru"] if x["kelompok"].startswith("anggota baru")), None),
        }
    return render_template("dashboard.html", m=m, r=ringkas, halaman="dashboard")


@app.route("/form")
def form():
    return render_template("form.html", threshold=THRESHOLD, halaman="form")


@app.route("/halaman/riwayat")
def halaman_riwayat():
    return render_template("riwayat.html", halaman="riwayat")


@app.route("/tentang")
def tentang():
    return render_template("tentang.html", m=muat_metrik(), threshold=THRESHOLD, halaman="tentang")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Kirim data JSON dengan Content-Type: application/json"}), 400

    errors = validasi(data)
    if errors:
        return jsonify({"error": "Input tidak valid", "detail": errors}), 400

    kategori_dikenal = data["kategori_buku"] in KATEGORI_DIKENAL
    proba, label = prediksi(PAKET, {k: data[k] for k in PAKET["fitur_masuk"]})
    probabilitas = round(float(proba[0]), 3)
    terlambat = int(label[0])
    anggota_baru = data["riwayat_pinjam"] == 0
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
        "anggota_baru": anggota_baru,
        "threshold": round(THRESHOLD, 3),
        "waktu_prediksi": waktu,
    }
    peringatan = []
    if not kategori_dikenal:
        peringatan.append("Kategori buku baru, tidak dikenal model.")
    if anggota_baru:
        peringatan.append("Anggota baru tanpa riwayat: prediksi memakai nilai default "
                          "rasio_telat dan kurang pasti.")
    if peringatan:
        hasil["peringatan"] = " ".join(peringatan)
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
