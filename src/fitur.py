# fitur.py — kontrak input model (dipakai latih_model.py dan app).
# Prediksi: tambah_fitur(data) -> pipeline.predict_proba -> bandingkan threshold.
import joblib
import numpy as np
import pandas as pd

MODEL_PATH = "app/model_terlambat.joblib"

RAW = ["jenis_anggota", "kategori_buku", "jumlah_buku", "batas_hari",
       "riwayat_pinjam", "riwayat_telat", "akhir_semester", "jarak_km"]
KAT = ["jenis_anggota", "kategori_buku"]
NUM = ["jumlah_buku", "batas_hari", "riwayat_pinjam", "riwayat_telat",
       "akhir_semester", "jarak_km", "rasio_telat"]


def tambah_fitur(X):
    """rasio_telat = riwayat_telat / riwayat_pinjam; 0.0 kalau tanpa riwayat (tanpa bagi nol)."""
    p = X["riwayat_pinjam"]
    return X.assign(rasio_telat=np.where(p > 0, X["riwayat_telat"] / p.replace(0, 1), 0.0))


def muat_model(path=MODEL_PATH):
    return joblib.load(path)


def prediksi(model, data):
    """data: dict satu transaksi ATAU DataFrame. Balikan (proba, label 0/1)."""
    X = pd.DataFrame([data]) if isinstance(data, dict) else data
    proba = model["pipeline"].predict_proba(tambah_fitur(X)[KAT + NUM])[:, 1]
    return proba, (proba >= model["threshold"]).astype(int)
