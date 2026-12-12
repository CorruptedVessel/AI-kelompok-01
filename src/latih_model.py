# latih_model.py — Model Engineer, Kelompok 1
# Satu sumber angka: 5-fold CV, tangga perbaikan, threshold, model final .joblib.
import json
import warnings

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_recall_curve, precision_score, recall_score,
                             roc_auc_score)
from sklearn.model_selection import (GridSearchCV, StratifiedKFold,
                                     cross_val_predict, cross_validate,
                                     train_test_split)
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

from fitur import KAT, NUM, RAW, muat_model, prediksi, tambah_fitur

warnings.filterwarnings("ignore", category=FutureWarning)  # C deprecated di sklearn 1.10

DATA = "data/peminjaman_buku_clean.csv"
MODEL_PATH = "app/model_terlambat.joblib"
HASIL = "hasil"
SEED = 42
TARGET_RECALL = 0.72  # panduan: minimal 0,65; baik 0,70; sangat baik 0,75
# 0,72 dipilih di atas 0,70 sebagai cadangan variasi sampel (data uji hanya 240 baris).


def prep(tanpa=()):
    return ColumnTransformer([
        ("kat", OneHotEncoder(handle_unknown="ignore"), KAT),
        ("num", StandardScaler(), [c for c in NUM if c not in tanpa]),
    ])


# rasio_telat dihitung DI DALAM Pipeline (FunctionTransformer), jadi ikut di-fit per fold.
# Sebelumnya dihitung sekali sebelum split: secara teknis tanpa kebocoran (row-wise, tanpa target),
# tetapi menaruhnya di Pipeline membuat perilaku latih == perilaku app dan menghilangkan asumsi
# itu. Pola ini diambil dari pipeline kandidat B.
def pipeline(model, tanpa=()):
    return make_pipeline(FunctionTransformer(tambah_fitur), prep(tanpa), model)


def pilih_threshold(y, proba, target=TARGET_RECALL):
    """Threshold dengan F1 terbaik di antara yang recall-nya >= target."""
    prec, rec, thr = precision_recall_curve(y, proba)
    f1 = 2 * prec * rec / np.maximum(prec + rec, 1e-12)
    for t in (target, 0.65, 0.0):
        ok = rec[:-1] >= t
        if ok.any():
            return float(thr[np.argmax(np.where(ok, f1[:-1], -1))])
    return 0.5


def metrik(y, pred, proba):
    tp, fn, fp, tn = confusion_matrix(y, pred, labels=[1, 0]).ravel()
    return {
        "accuracy": round(accuracy_score(y, pred), 3),
        "precision": round(precision_score(y, pred, zero_division=0), 3),
        "recall": round(recall_score(y, pred, zero_division=0), 3),
        "f1": round(f1_score(y, pred, zero_division=0), 3),
        "roc_auc": round(roc_auc_score(y, proba), 3),
        "tp": int(tp), "fn": int(fn), "fp": int(fp), "tn": int(tn),
    }


def baris(nama, m):
    return (f'{nama},{m["accuracy"]},{m["precision"]},{m["recall"]},'
            f'{m["f1"]},{m["roc_auc"]},{m["fn"]},{m["fp"]}')


df = pd.read_csv(DATA)
X, y = df[RAW], df["terlambat"]  # RAW = seluruh kolom input; rasio_telat dibuat Pipeline
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=SEED)

kandidat = {
    "Baseline": pipeline(DummyClassifier(strategy="most_frequent")),
    "Logistic Regression": pipeline(
        LogisticRegression(class_weight="balanced", max_iter=1000, random_state=SEED)),
    "Random Forest": pipeline(RandomForestClassifier(
        n_estimators=200, min_samples_leaf=5, class_weight="balanced", random_state=SEED)),
    "MLP": pipeline(MLPClassifier(hidden_layer_sizes=(8,), max_iter=2000, random_state=SEED)),
}

# ---------- 1. 5-fold CV empat model (data latih) ----------
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
skor = ["accuracy", "precision", "recall", "f1", "roc_auc"]
cv_rows = ["Model," + ",".join(s.upper() if s == "roc_auc" else s.title() for s in skor)]
for nama, m in kandidat.items():
    h = cross_validate(m, X_tr, y_tr, cv=cv, scoring=skor)
    cv_rows.append(nama + "," + ",".join(
        f'{h["test_" + s].mean():.3f} ± {h["test_" + s].std():.3f}' for s in skor))
    print(cv_rows[-1])
open(f"{HASIL}/tabel_5fold_cv.csv", "w").write("\n".join(cv_rows) + "\n")

# ---------- 2. Tangga perbaikan ----------
lr = LogisticRegression(max_iter=1000, random_state=SEED)
tangga = []

m = pipeline(lr)
m.fit(X_tr, y_tr)
tangga.append(("A. LR tanpa class weight (thr 0,50)", metrik(y_te, m.predict(X_te),
                                                           m.predict_proba(X_te)[:, 1])))

m = pipeline(LogisticRegression(class_weight="balanced", max_iter=1000, random_state=SEED),
             tanpa=("rasio_telat",))
m.fit(X_tr, y_tr)
tangga.append(("B. + class_weight balanced (thr 0,50)",
               metrik(y_te, m.predict(X_te), m.predict_proba(X_te)[:, 1])))

# Rekayasa fitur: rasio_telat = riwayat_telat / riwayat_pinjam (panduan §4). Sebelumnya fitur ini
# sudah ada di semua pipeline sehingga kontribusinya tidak pernah terlihat sebagai satu tahap.
m = pipeline(LogisticRegression(class_weight="balanced", max_iter=1000, random_state=SEED))
m.fit(X_tr, y_tr)
tangga.append(("C. + rasio_telat (thr 0,50)",
               metrik(y_te, m.predict(X_te), m.predict_proba(X_te)[:, 1])))

grid = GridSearchCV(
    pipeline(LogisticRegression(class_weight="balanced", max_iter=1000, random_state=SEED)),
    {"logisticregression__C": [0.01, 0.1, 1, 10]}, scoring="f1", cv=cv, n_jobs=-1)
grid.fit(X_tr, y_tr)
best = grid.best_estimator_
print("C terbaik:", grid.best_params_)
tangga.append(("D. + GridSearchCV (thr 0,50)",
               metrik(y_te, best.predict(X_te), best.predict_proba(X_te)[:, 1])))

oof_tr = cross_val_predict(best, X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
thr = pilih_threshold(y_tr, oof_tr)
proba_te = best.predict_proba(X_te)[:, 1]
pred_te = (proba_te >= thr).astype(int)
akhir = metrik(y_te, pred_te, proba_te)
tangga.append((f"E. + threshold {thr:.3f} (tuning OOF latih)", akhir))

# E': estimasi jujur — threshold dituning di 4 fold, diuji di fold sisa
pred_nested = np.zeros(len(y_tr), dtype=int)
for tr_idx, va_idx in cv.split(X_tr, y_tr):
    f = pipeline(LogisticRegression(
        C=grid.best_params_["logisticregression__C"],
        class_weight="balanced", max_iter=1000, random_state=SEED))
    f.fit(X_tr.iloc[tr_idx], y_tr.iloc[tr_idx])
    t = pilih_threshold(y_tr.iloc[tr_idx],
                        cross_val_predict(f, X_tr.iloc[tr_idx], y_tr.iloc[tr_idx],
                                          cv=5, method="predict_proba")[:, 1])
    pred_nested[va_idx] = (f.predict_proba(X_tr.iloc[va_idx])[:, 1] >= t).astype(int)
tangga.append(("E'. Threshold nested (estimasi jujur)",
               metrik(y_tr, pred_nested, cross_val_predict(best, X_tr, y_tr,
                                                           cv=cv, method="predict_proba")[:, 1])))

rows = ["Tahap,Accuracy,Precision,Recall,F1,ROC-AUC,FN,FP"] + [baris(n, v) for n, v in tangga]
open(f"{HASIL}/tabel_sebelum_sesudah.csv", "w").write("\n".join(rows) + "\n")
for n, v in tangga:
    print(n, v)

# ---------- 3b. Uji fitur jarak_km (rumusan masalah charter: privasi sosio-ekonomi) ----------
uji_jarak = ["Kondisi,CV F1,CV Recall,Uji F1,Uji Recall,Uji Precision,Uji FPR"]
for label, tanpa in [("dengan jarak_km", ()), ("tanpa jarak_km", ("jarak_km",))]:
    m2 = pipeline(LogisticRegression(C=grid.best_params_["logisticregression__C"],
                                     class_weight="balanced", max_iter=1000,
                                     random_state=SEED), tanpa=tanpa)
    h = cross_validate(m2, X_tr, y_tr, cv=cv, scoring=["f1", "recall"])
    t = pilih_threshold(y_tr, cross_val_predict(m2, X_tr, y_tr, cv=cv,
                                                method="predict_proba")[:, 1])
    m2.fit(X_tr, y_tr)
    pr = m2.predict_proba(X_te)[:, 1]
    pd_ = (pr >= t).astype(int)
    tp2, fn2, fp2, tn2 = confusion_matrix(y_te, pd_, labels=[1, 0]).ravel()
    uji_jarak.append(
        f'{label},{h["test_f1"].mean():.3f},{h["test_recall"].mean():.3f},'
        f'{f1_score(y_te, pd_, zero_division=0):.3f},{recall_score(y_te, pd_, zero_division=0):.3f},'
        f'{precision_score(y_te, pd_, zero_division=0):.3f},{fp2 / max(fp2 + tn2, 1):.3f}')
    print(uji_jarak[-1])
open(f"{HASIL}/tabel_jarak_km.csv", "w").write("\n".join(uji_jarak) + "\n")

# ---------- 4. Model final + artefak ----------
# Threshold HANYA dari OOF data latih (panduan §12). Sebelumnya di sini threshold dipilih
# ulang dari OOF seluruh 1.200 baris sehingga data uji ikut menentukan keputusan.
thr_final = thr
best.fit(X, y)  # refit seluruh data; keputusan (C, threshold) sudah dikunci di data latih
oof_all = cross_val_predict(best, X, y, cv=cv, method="predict_proba")[:, 1]
pred_all = (oof_all >= thr_final).astype(int)  # hanya untuk profil FN/FP, bukan memilih apa pun

joblib.dump({"pipeline": best, "threshold": thr_final, "fitur_masuk": RAW,
             "fitur_model": KAT + NUM, "versi": "1.1", "sklearn": sklearn.__version__},
            MODEL_PATH)

# FN/FP per kelompok (prediksi out-of-fold, seluruh 1.200 transaksi)
def tabel_per(kolom):
    rows = []
    for nama_grup, idx in df.groupby(kolom).groups.items():
        yg, pg = y.loc[idx], pred_all[idx]
        tp, fn, fp, tn = confusion_matrix(yg, pg, labels=[1, 0]).ravel()
        rows.append({
            kolom: nama_grup, "n": len(idx), "Aktual telat": int(yg.sum()),
            "TP": int(tp), "FN": int(fn), "FP": int(fp), "TN": int(tn),
            "Recall": round(tp / max(tp + fn, 1), 3),
            "FN rate": round(fn / max(tp + fn, 1), 3),
            "FP rate": round(fp / max(fp + tn, 1), 3),
            "Precision": round(tp / max(tp + fp, 1), 3),
        })
    return pd.DataFrame(rows)


tabel_jenis = tabel_per("jenis_anggota")
tabel_jenis.to_csv(f"{HASIL}/tabel_fn_fp_per_jenis.csv", index=False)
print(tabel_jenis.to_string(index=False))

tabel_kategori = tabel_per("kategori_buku").sort_values("n", ascending=False)
tabel_kategori.to_csv(f"{HASIL}/tabel_fn_fp_per_kategori.csv", index=False)
print()
print(tabel_kategori.to_string(index=False))

# ---------- 3c. Interpretabilitas fitur (rumusan masalah 2) ----------
nama_fitur = (list(best.named_steps["columntransformer"]
                   .named_transformers_["kat"].get_feature_names_out(KAT)) + NUM)
koef = pd.Series(best.named_steps["logisticregression"].coef_[0], index=nama_fitur)
koef = koef.reindex(koef.abs().sort_values(ascending=False).index)
pd.DataFrame({"fitur": koef.index, "koefisien": koef.round(3).values}).to_csv(
    f"{HASIL}/tabel_koefisien.csv", index=False)
print()
print("Koefisien (fitur numerik sudah distandardisasi):")
print(koef.round(3).to_string())

# ---------- 3d. Anggota baru tanpa riwayat (rumusan masalah 5) ----------
baru = df["riwayat_pinjam"].eq(0)
rows = []
for label, mask in [("anggota baru (riwayat_pinjam=0)", baru), ("seluruh data", slice(None))]:
    yg, pg = y[mask], pred_all[mask]
    tp3, fn3, fp3, tn3 = confusion_matrix(yg, pg, labels=[1, 0]).ravel()
    rows.append({"kelompok": label, "n": int(len(yg)),
                 "aktual telat": int(yg.sum()), "prediksi terlambat": int(pg.sum()),
                 "TP": int(tp3), "FN": int(fn3), "FP": int(fp3), "TN": int(tn3),
                 "Recall": round(tp3 / max(tp3 + fn3, 1), 3),
                 "FPR": round(fp3 / max(fp3 + tn3, 1), 3),
                 "rata proba": round(float(oof_all[mask].mean()), 3),
                 "proba min": round(float(oof_all[mask].min()), 3),
                 "proba max": round(float(oof_all[mask].max()), 3)})
ringkas_baru = pd.DataFrame(rows)
ringkas_baru.to_csv(f"{HASIL}/tabel_anggota_baru.csv", index=False)
print()
print(ringkas_baru.to_string(index=False))

# Confusion matrix data uji (dengan threshold final)
cm = confusion_matrix(y_te, (proba_te >= thr_final).astype(int))
fig, ax = plt.subplots(figsize=(4.5, 4))
ax.imshow(cm, cmap="Blues")
for (i, j), v in np.ndenumerate(cm):
    ax.text(j, i, v, ha="center", va="center", fontsize=14,
            color="white" if v > cm.max() / 2 else "black")
ax.set_xticks([0, 1], ["Tepat waktu", "Terlambat"])
ax.set_yticks([0, 1], ["Tepat waktu", "Terlambat"])
ax.set_xlabel("Prediksi")
ax.set_ylabel("Aktual")
ax.set_title(f"Confusion matrix uji (thr {thr_final:.3f})")
fig.tight_layout()
fig.savefig(f"{HASIL}/gambar_confusion_matrix.png", dpi=120)

tabel_jenis.set_index("jenis_anggota")[["FN", "FP"]].plot.bar(
    color=["#c0392b", "#f39c12"], figsize=(5, 3.5))
plt.ylabel("Jumlah kasus")
plt.title("FN dan FP per jenis peminjam")
plt.tight_layout()
plt.savefig(f"{HASIL}/gambar_fn_fp_per_jenis.png", dpi=120)

tabel_kategori.set_index("kategori_buku")[["FN", "FP"]].plot.bar(
    color=["#c0392b", "#f39c12"], figsize=(5, 3.5))
plt.ylabel("Jumlah kasus")
plt.title("FN dan FP per kategori buku")
plt.tight_layout()
plt.savefig(f"{HASIL}/gambar_fn_fp_per_kategori.png", dpi=120)

selisih = tabel_jenis["Recall"].max() - tabel_jenis["Recall"].min()
ringkas = {
    "threshold": round(thr_final, 3),
    "uji_akhir": akhir,
    "sebelum_sesudah": [{"tahap": n, **v} for n, v in tangga],
    "cv_terbaik": {"model": "Logistic Regression", "C": grid.best_params_["logisticregression__C"]},
    "per_jenis": tabel_jenis.to_dict("records"),
    "per_kategori": tabel_kategori.to_dict("records"),
    "koefisien": dict(zip(koef.index, koef.round(3))),
    "anggota_baru": ringkas_baru.to_dict("records"),
    "selisih_recall": round(float(selisih), 3),
}
json.dump(ringkas, open(f"{HASIL}/metrik_final.json", "w"), indent=2)

print(f"\nThreshold final {thr_final:.3f} | uji: F1 {akhir['f1']} recall {akhir['recall']} "
      f"| selisih recall {selisih:.3f}")

# self-check lewat jalur yang akan dipakai app
muat = muat_model()
proba_muat, label_muat = prediksi(muat, X_te)
assert np.allclose(proba_muat, best.predict_proba(X_te)[:, 1])
assert set(np.unique(label_muat)) <= {0, 1}
assert 0 <= thr_final <= 1 and akhir["fn"] + akhir["tp"] > 0
baru = {**{k: 0 for k in RAW}, "jenis_anggota": "mahasiswa",
        "kategori_buku": "majalah", "jumlah_buku": 1, "batas_hari": 7}
p_baru, l_baru = prediksi(muat, baru)  # riwayat_pinjam=0, kategori tak dikenal
assert np.isfinite(p_baru[0]) and 0 <= p_baru[0] <= 1 and l_baru[0] in (0, 1)
print("self-check OK")
