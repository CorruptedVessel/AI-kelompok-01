import pandas as pd

df = pd.read_csv("data/peminjaman_buku_clean.csv")

print("=== 1. PROPORSI TERLAMBAT KESELURUHAN (%) ===")
print(df["Terlambat"].value_counts(normalize=True).mul(100).round(2))

print("\n=== 2. PROPORSI TERLAMBAT PER JENIS PEMINJAM (%) ===")
print(pd.crosstab(df["Jenis Peminjam"], df["Terlambat"], normalize="index").mul(100).round(2))

print("\n=== 3. PROPORSI TERLAMBAT PER KATEGORI BUKU (%) ===")
print(pd.crosstab(df["Kategori Buku"], df["Terlambat"], normalize="index").mul(100).round(2))

print("\n=== 4. SIMULASI FITUR RASIO_TELAT PER ANGGOTA ===")
df["rasio_telat"] = df.groupby("ID Anggota")["Terlambat"].transform("mean").round(3)
print(df[["ID Anggota", "Jenis Peminjam", "Terlambat", "rasio_telat"]].head(10))