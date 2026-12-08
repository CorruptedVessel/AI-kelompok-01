import glob
import pandas as pd

# 1. Baca file Excel mulai baris ke-4
files = glob.glob("../datadummy/Data_Peminjaman_Buku_1*.xlsx")
file_path = files[0] if files else "../datadummy/Data_Peminjaman_Buku.xlsx"
df = pd.read_excel(file_path, skiprows=3)

# 2. Hapus kolom/baris kosong, baris footer, dan duplikat
df = df.dropna(axis=1, how="all").dropna(subset=["Terlambat"]).drop_duplicates().copy()

# 3. Rapikan format tanggal, teks, dan bilangan bulat
for col in df.columns:
    if pd.api.types.is_datetime64_any_dtype(df[col]):
        df[col] = df[col].dt.strftime("%Y-%m-%d")
    elif pd.api.types.is_string_dtype(df[col]) or df[col].dtype == "object":
        df[col] = df[col].astype(str).str.strip()

kolom_int = ["Jumlah Buku", "Lama Keterlambatan (Hari)", "Akhir Semester", "Terlambat"]
for col in kolom_int:
    if col in df.columns:
        df[col] = df[col].astype(int)

# 4. Pseudonimisasi ID Anggota dan Nama Anggota
unik_id = df["ID Anggota"].unique()
map_id = {val: f"ID_{i+1:04d}" for i, val in enumerate(unik_id)}
df["ID Anggota"] = df["ID Anggota"].map(map_id)

unik_nama = df["Nama Anggota"].unique()
map_nama = {val: f"USER_{i+1:04d}" for i, val in enumerate(unik_nama)}
df["Nama Anggota"] = df["Nama Anggota"].map(map_nama)

# 5. Simpan hasil bersih ke folder data
output_path = "data/peminjaman_buku_clean.csv"
df.to_csv(output_path, index=False)

print("Selesai! Total baris:", len(df))
print(df[["ID Anggota", "Nama Anggota", "Jenis Peminjam", "Kategori Buku", "Terlambat"]].head())