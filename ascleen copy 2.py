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


df = pd.read_csv("cleansing3b.csv")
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



import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="darkgrid")

avg_perkelas = df.groupby("kelas")["nilai"].mean().reset_index()
plt.figure()
sns.barplot(data=avg_perkelas, x="kelas", y="nilai", palette="plasma")
plt.title("Score average per kelas")
plt.xlabel("")
plt.ylabel("")
plt.ylim(0,100)
plt.show()

# rata rata permapel
avg_permapel = df.groupby("mapel")["nilai"].mean().reset_index()
plt.figure()
sns.barplot(data=avg_permapel, x="nilai", y="mapel", orient="h", palette="plasma")
plt.title("Score average per mapel")
plt.xlim(0,100)
plt.show()

# rata rata nilai ujian per tanggal
avg_perdate = df.groupby("tanggal_ujian")["nilai"].mean().reset_index()
plt.figure()
sns.lineplot(data=avg_perdate, x="tanggal_ujian", y="nilai", palette="plasma")
plt.title("Score average per tanggal")
plt.legend("Fu")
plt.show()

# rata rata nilai ujian per tanggal dan nilai maks nilai pertanggal
avg_perdate = df.groupby("tanggal_ujian")["nilai"].mean().reset_index()
max_perdate = df.groupby("tanggal_ujian")["nilai"].max().reset_index()

avg_perdate["tanggal_ujian"] = pd.to_datetime(avg_perdate["tanggal_ujian"]).dt.strftime("%d-%m-%y")
max_perdate["tanggal_ujian"] = pd.to_datetime(max_perdate["tanggal_ujian"]).dt.strftime("%d-%m-%y")

plt.figure()

sns.lineplot(data=avg_perdate, x="tanggal_ujian", linewidth=3, marker="o", markersize=5, y="nilai", label="Avg Per Tanggal", color="red")
sns.barplot(data=max_perdate, x="tanggal_ujian", color="green", y="nilai", label="Max per tanggal")

plt.title("Score average dan maks per tanggal")
plt.legend(title="Legendarisme", loc="best")
plt.show()