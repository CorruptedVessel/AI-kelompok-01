import hashlib
import pandas as pd

# 1. Baca dataset hasil bangkitan kode_awal_k1.py
df = pd.read_csv("peminjaman_buku.csv")

# 2. Hapus duplikat dan pastikan nggak ada nilai kosong
df = df.drop_duplicates().copy()
assert df.isnull().sum().sum() == 0, "Masih ada nilai kosong!"

# 3. Pseudonimisasi kolom id_anggota
df["id_anggota"] = df["id_anggota"].apply(
    lambda x: "PID_" + hashlib.sha256(f"k1_{x}".encode()).hexdigest()[:8]
)

# 4. Simpan hasil bersih ke folder data
df.to_csv("data/peminjaman_buku_clean.csv", index=False)

print("Selesai! Total baris:", len(df))
print("Proporsi terlambat:", round(df["terlambat"].mean() * 100, 2), "%")
print(df.head())