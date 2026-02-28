import pandas as pd
import os
# dataframe
os.system("cls" if os.name == "nt" else "clear")

# 1. hitung nilai akhir, dengan ketentuan:
# a. nilai tugas bobotnya 20%

df = pd.read_csv("score.csv")

df["Nilai_Akhir"] = df["Nilai_Tugas"] * 0.2 + df["Nilai_UTS"] * 0.3 + df["Nilai_UAS"] * 0.5

print(df)
print(f"Avg: {df['Nilai_Akhir'].mean()}; Std. dev: {df['Nilai_Akhir'].std()}; Min: {df['Nilai_Akhir'].min()}; Max: {df['Nilai_Akhir'].max()}")
print("="*80)
print(df.describe())

# Ada satu siswa yang tidak lulus dengan nilai akhir minimum 63.2, selainkan siswa lainnya semua lulus dengan maksimal 97.5, rata-rata 84.03, dan standar deviasi 11.28