import numpy as np
import pandas as pd

df = pd.read_csv("data/peminjaman_buku_clean.csv")

print("=== 1. PROPORSI TERLAMBAT KESELURUHAN (%) ===")
print(df["terlambat"].value_counts(normalize=True).mul(100).round(2))

print("\n=== 2. PROPORSI TERLAMBAT PER JENIS ANGGOTA (%) ===")
print(pd.crosstab(df["jenis_anggota"], df["terlambat"], normalize="index").mul(100).round(2))

print("\n=== 3. PROPORSI TERLAMBAT PER KATEGORI BUKU (%) ===")
print(pd.crosstab(df["kategori_buku"], df["terlambat"], normalize="index").mul(100).round(2))

print("\n=== 4. REKAYASA FITUR RASIO_TELAT ===")
df["rasio_telat"] = np.where(
    df["riwayat_pinjam"] > 0,
    (df["riwayat_telat"] / df["riwayat_pinjam"]).round(3),
    0.0,
)
print(df[["id_anggota", "jenis_anggota", "riwayat_pinjam", "riwayat_telat", "rasio_telat", "terlambat"]].head(10))