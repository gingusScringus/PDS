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

df = pd.read_csv("cleansing2.csv")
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