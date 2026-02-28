#0. buang spasi depan dan di belakang
#1. duplikat data
#2. nilai ada yang bukan angka (abc)
#3. missing value dikolom nilai
#4. missing value di kolom kehadiran
#5. format tanggal tidak konsisten
#6. kehadiran tidak konsisten
#7. yang kehadirannya alfa, di 0 kan nilainya
#8. range nilai harus diantara 0 dan 100
#9. mapel math mtk matematik dan matematika diubah menjadi Matematika

import pandas as pd


df = pd.read_csv("cleansing3.csv")
print("data awal: ")
print("="*20)
print(df)

#print()

print("\n0. clear spasi untuk semua kolom")
print("="*20)
#df['nis'] = df['nis'].astype(str).str.strip()
#df['nama'] = df['nama'].str.strip()
#df['kelas'] = df['kelas'].str.strip()
#df['mapel'] = df["mapel"].str.strip()
#df['nilai'] = df["nilai"].astype(str).str.strip()
#df['kehadiran'] = df['kehadiran'].str.strip()
#df['tanggal_ujian'] = df['tanggal_ujian'].astype(str).str.strip()

# handle missing kehadiran before forcing columns to str
df["kehadiran"] = df["kehadiran"].fillna("hadir")

columns =  ["nis", "nama", "kelas", "mapel", "nilai", "tanggal_ujian", "kehadiran"]
for i in columns:
    df[i] = df[i].astype(str).str.strip()
print(df)


print("\n1. remove duplicate data")
print("="*80)
df = df.drop_duplicates()
print(df)

print("\n2. nilai yang bukan angka")
print("="*80)
df["nilai"] = pd.to_numeric(df["nilai"], errors='coerce')
print(df)

print("\n3. nilai NaN diubah menjadi rata2")
print("="*80)
# fill NaN with rounded mean, then round column to 2 decimals
mean_val = round(df['nilai'].mean(), 2)
df["nilai"] = df["nilai"].fillna(mean_val)
df["nilai"] = df["nilai"].round(2)
#df["nilai"] = df["nilai"].fillna(df['nilai'].min())
#df['nilai'] = df["nilai"].fillna(65)
#df = df.dropna(subset=['nilai'])
print(df)

print("\n4. kehadiran")
print("="*80)
df["kehadiran"] = df["kehadiran"].fillna("hadir")
df["kehadiran"] = df["kehadiran"].str.lower().str.capitalize()
#df["kehadiran"] = df["kehadiran"].str.upper()
#df["kehadiran"] = df["kehadiran"].str.lower()
print(df)

print("\n5. alfa => nilainya nol")
print("="*80)
df["nilai"] = df["nilai"].where(df["kehadiran"] != "Alfa", 0)
print(df)

print("\n6. tanggal ujian")
print("="*80)
df['tanggal_ujian'] = pd.to_datetime(df["tanggal_ujian"], errors="coerce")
df["tanggal_ujian"] = df["tanggal_ujian"].fillna("2024-01-10")
#df["tanggal_ujian"] = df["tanggal_ujian"].fillna(pd.Timestamp.today())
print(df)

print("\n7. range nilai")
print("="*80)
df["nilai"] = df["nilai"].clip(0,100)
print(df)

print("\n8. mapel menjadi Matematika")
print("="*80)
df["mapel"] = df["mapel"].str.capitalize()
df["mapel"] = df["mapel"].replace({
    "Mtk" : "Matematika",
    "Matematik": "Matematika",
    "Math": "Matematika"
})
print(df)

print(df.describe())

# outlier check 
# 1. numpy = statistik fungsi (mean, average, std)
# 2. pandas = process data (csv, excel, cleansing)
# 3. matplotlib = visualisasi

import numpy as np
import matplotlib.pyplot as plt

df.boxplot(column="nilai")
plt.title("Sebaran nilai")
plt.show()
plt.savefig("boxplot.png")

df.boxplot(column="nilai", by="kelas")
plt.suptitle("")
plt.title("Sebaran nilai perkelas")
plt.show()
plt.savefig("boxplot_by_kelas.png")

# visualisasi 
# 3. menampilkan rata2 perkelas
# hasil groupby -> series
# untuk grafik -> dataframe (index, judul kolom)

avg_perkelas = df.groupby("kelas")["nilai"].mean().reset_index()
print(avg_perkelas)

plt.bar(avg_perkelas["kelas"], avg_perkelas["nilai"])
plt.title("Score avg by class")
plt.xlabel("Class")
plt.ylabel("Score")
plt.ylim(0, 100)
plt.show()

# 4. menampilkan rata2 per kelas untuk yang HADIR saja
data_hadir = df[df["kehadiran"] == "Hadir"]
print(data_hadir)

avg_perkelas_hadir = data_hadir.groupby("kelas")["nilai"].mean().reset_index()

plt.barh(avg_perkelas_hadir["kelas"], avg_perkelas_hadir["nilai"])
plt.title("Score avg by class (attendance only)")
plt.ylabel("Score")
plt.xlabel("Class")
plt.xlim(0, 100)
plt.show()

# 5. menampilkan jumlah siswa mengikuti ujian per mata pelajaran
count_permapel = data_hadir.groupby("mapel")["nilai"].count().reset_index()
# colors_permapel = df["mapel"].map({"Matematika": "red", "Bahasa": "green"})
plt.barh(count_permapel["mapel"], count_permapel["nilai"], color="green")
plt.title("Attendance by mapel")
plt.ylabel("Count")
plt.xlabel("Mapel")
plt.show()

# 6. menampilkan jumlah siswa yang mengikuti ujian permapel menggunakan pie chart
count_permapel = data_hadir["mapel"].value_counts()
print(count_permapel)

plt.pie(count_permapel, labels=list(count_permapel.index), autopct="%.1f%%")
plt.show()