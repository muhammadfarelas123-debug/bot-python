import pandas as pd
from pathlib import Path

FILE = Path("data_dummy.csv")

KOLOM_WAJIB = [
    "usia", "gender", "jam_smartphone", "menit_sebelum_tidur",
    "hari_sebelum_tidur", "jam_tidur", "kualitas_tidur",
    "mengantuk", "gangguan_tidur"
]

if not FILE.exists():
    raise SystemExit("File data_dummy.csv belum ada. Jalankan: python generate_dummy.py")

df = pd.read_csv(FILE)

missing_columns = [col for col in KOLOM_WAJIB if col not in df.columns]
if missing_columns:
    raise SystemExit(f"Kolom belum tersedia: {missing_columns}")

if df.empty:
    raise SystemExit("Data masih kosong.")

if df[KOLOM_WAJIB].isnull().any().any():
    raise SystemExit("Ada sel kosong pada kolom wajib.")

if not df["usia"].between(17, 25).all():
    raise SystemExit("Ada usia di luar rentang 17–25.")

if not df["hari_sebelum_tidur"].between(1, 7).all():
    raise SystemExit("Ada nilai hari_sebelum_tidur di luar 1–7.")

print("Validasi berhasil!")
print("Jumlah data:", len(df))
print("Jumlah kolom wajib:", len(KOLOM_WAJIB))
print("Nama kolom dan data wajib tersedia.")
