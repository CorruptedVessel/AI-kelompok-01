# uji_tambahan.py — dua eksperimen lanjutan (bukan mengubah model final):
# 1) variasi class_weight x target recall -> apakah target baik charter tercapai di data uji
# 2) stabilitas F1/recall antar-seed (5 seed x 5 fold)
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
import warnings

warnings.filterwarnings("ignore")
from fitur import KAT, NUM, tambah_fitur

SEED, C = 42, 0.01
df = tambah_fitur(pd.read_csv("data/peminjaman_buku_clean.csv"))
X, y = df[KAT + NUM], df["terlambat"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=SEED)
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)


def prep():
    return ColumnTransformer([("kat", OneHotEncoder(handle_unknown="ignore"), KAT),
                              ("num", StandardScaler(), NUM)])


def model(cw):
    return make_pipeline(prep(), LogisticRegression(C=C, class_weight=cw, max_iter=1000,
                                                    random_state=SEED))


def pilih_threshold(y_true, proba, target):
    from sklearn.metrics import precision_recall_curve
    prec, rec, thr = precision_recall_curve(y_true, proba)
    f1 = 2 * prec * rec / np.maximum(prec + rec, 1e-12)
    ok = rec[:-1] >= target
    if not ok.any():
        return 0.5
    return float(thr[np.argmax(np.where(ok, f1[:-1], -1))])


from sklearn.metrics import confusion_matrix

# ---------- 1. class_weight x target recall ----------
rows = []
for label, cw in [("balanced", "balanced"), ("{0:1, 1:2}", {0: 1, 1: 2}),
                  ("{0:1, 1:3}", {0: 1, 1: 3}), ("{0:1, 1:4}", {0: 1, 1: 4})]:
    m = model(cw)
    h = cross_validate(m, X_tr, y_tr, cv=cv, scoring=["f1", "recall"])
    m.fit(X_tr, y_tr)
    oof = cross_val_predict(m, X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
    proba_te = m.predict_proba(X_te)[:, 1]
    for target in (0.70, 0.75):
        thr = pilih_threshold(y_tr, oof, target)
        pred = (proba_te >= thr).astype(int)
        tp, fn, fp, tn = confusion_matrix(y_te, pred, labels=[1, 0]).ravel()
        rows.append({
            "class_weight": label, "target recall OOF": target, "threshold": round(thr, 3),
            "CV F1": round(h["test_f1"].mean(), 3), "CV Recall": round(h["test_recall"].mean(), 3),
            "Uji F1": round(2 * tp / max(2 * tp + fp + fn, 1), 3),
            "Uji Recall": round(tp / max(tp + fn, 1), 3),
            "Uji Precision": round(tp / max(tp + fp, 1), 3),
            "Uji FPR": round(fp / max(fp + tn, 1), 3), "FP": int(fp), "FN": int(fn),
        })
tabel = pd.DataFrame(rows)
tabel.to_csv("hasil/tabel_class_weight.csv", index=False)
print(tabel.to_string(index=False))

# ---------- 1b. Protokol jujur: seleksi config dengan nested CV di data latih saja ----------
# Tiap fold: threshold dituning di inner CV, diuji di fold luar. Data uji tidak dipakai memilih.
from sklearn.base import clone
from sklearn.metrics import f1_score, recall_score

jujur = []
for label, cw in [("balanced", "balanced"), ("{0:1, 1:2}", {0: 1, 1: 2}),
                  ("{0:1, 1:3}", {0: 1, 1: 3}), ("{0:1, 1:4}", {0: 1, 1: 4})]:
    f1s, recs = [], []
    for tr, va in StratifiedKFold(5, shuffle=True, random_state=SEED).split(X_tr, y_tr):
        f = clone(model(cw)).fit(X_tr.iloc[tr], y_tr.iloc[tr])
        t = pilih_threshold(y_tr.iloc[tr],
                            cross_val_predict(clone(model(cw)), X_tr.iloc[tr], y_tr.iloc[tr],
                                              cv=5, method="predict_proba")[:, 1], 0.70)
        pred = (f.predict_proba(X_tr.iloc[va])[:, 1] >= t).astype(int)
        f1s.append(f1_score(y_tr.iloc[va], pred))
        recs.append(recall_score(y_tr.iloc[va], pred))
    jujur.append({"class_weight": label, "CV jujur F1": round(np.mean(f1s), 3),
                  "CV jujur Recall": round(np.mean(recs), 3),
                  "std F1": round(np.std(f1s), 3)})
jujur = pd.DataFrame(jujur)
jujur.to_csv("hasil/tabel_protokol_jujur.csv", index=False)
print()
print(jujur.to_string(index=False))

# ---------- 2. stabilitas antar-seed ----------
m = model("balanced")
stab = []
for seed in range(5):
    h = cross_validate(m, X_tr, y_tr, scoring=["f1", "recall"],
                       cv=StratifiedKFold(5, shuffle=True, random_state=seed))
    stab.append({"seed": seed, "F1": h["test_f1"].mean(), "Recall": h["test_recall"].mean()})
stab = pd.DataFrame(stab)
ringkas = pd.DataFrame([{
    "metrik": "F1", "mean": round(stab["F1"].mean(), 3), "std antar-seed": round(stab["F1"].std(), 3),
    "min": round(stab["F1"].min(), 3), "max": round(stab["F1"].max(), 3)},
    {"metrik": "Recall", "mean": round(stab["Recall"].mean(), 3),
     "std antar-seed": round(stab["Recall"].std(), 3),
     "min": round(stab["Recall"].min(), 3), "max": round(stab["Recall"].max(), 3)}])
ringkas.to_csv("hasil/tabel_stabilitas_seed.csv", index=False)
print()
print(ringkas.to_string(index=False))

assert tabel["Uji Recall"].between(0, 1).all()
assert ringkas["std antar-seed"].notna().all()
print("self-check OK")
