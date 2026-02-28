import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

sns.set_theme()

st.set_page_config(page_title="Data Cleansing + Visualization", layout="wide")
# streamlit run st.py

# upload -> cleansing -> process -> visualisasi

st.title("DataScicc")

# 1. upload csv
st.sidebar.header("Upload Data")
uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is None:
    st.error("Pls upload CSV")
    st.stop()

df = pd.read_csv(uploaded_file)
st.subheader("1. Hasil Upload")
st.dataframe(df)

# 2. cleansing
df_cleanse = df.copy()

# 2a. drop duplicates
df_cleanse = df.drop_duplicates()

# 2b. non numeric to None
df_cleanse["nilai"] = pd.to_numeric(df_cleanse["nilai"], errors="coerce")

# 2c. nilai blank di isi dengan rata rata nilai
df_cleanse["nilai"] = df_cleanse["nilai"].fillna(df_cleanse["nilai"].mean())
# 2d. kehadiran missing di isi hadir dan huruf dibuat konsisten
df_cleanse["kehadiran"] = df_cleanse["kehadiran"].replace("nan", pd.NA)
df_cleanse["kehadiran"] = df_cleanse["kehadiran"].fillna("hadir")
df_cleanse["kehadiran"] = df_cleanse["kehadiran"].str.strip().str.capitalize()

# 2e. siswa keharidan absen di set nilainya 0
df_cleanse["nilai"] = df_cleanse["nilai"].where(df_cleanse["kehadiran"] != "Alfa", 0)

# 2f. format tanggal 
df_cleanse["tanggal_ujian"] = pd.to_datetime(df_cleanse["tanggal_ujian"], errors="coerce")
df_cleanse["tanggal_ujian"] = df_cleanse["tanggal_ujian"].fillna(pd.Timestamp("2024-01-10"))

# 2g. range nilai hanya bisa dari 0-100
df_cleanse["nilai"] = df_cleanse["nilai"].clip(0, 100)

# 2h. konsistensi nama mapel
df_cleanse["mapel"] = df_cleanse["mapel"].astype(str).str.strip().str.upper()
df_cleanse["mapel"] = df_cleanse["mapel"].replace({
    "MTK": "Matematika",
    "MATEMATIK": "Matematika",
    "MATEMATIKA": "Matematika",
    "MATH": "Matematika",
    "BAHASA": "Bahasa Indonesia"
})

df_cleanse = df_cleanse.drop_duplicates().reset_index()

st.subheader("2. Cleansed data")
st.dataframe(df_cleanse)

# 3. Processing
st.subheader("3. Statistik Descriptive")

data_mapel = ["All"] + sorted(df_cleanse["mapel"].unique().tolist())
selected_mapel = st.selectbox("Pilih Mapel", data_mapel)

df_filtered = df_cleanse.copy()
if (selected_mapel != "All"):
    df_filtered = df_filtered[df_cleanse["mapel"] == selected_mapel]
st.dataframe(df_filtered.describe())

st.download_button("Download CSV", df_filtered.to_csv(), file_name="data.csv", mime="text/csv")

# 4. Visualisasi (Chart)
# 4a. menampilkan rata rata nilai per kelas sesuai mapel yang dipilih

avg_perkelas = df_filtered.groupby("kelas")["nilai"].mean().reset_index()
plt.figure()
sns.barplot(data=avg_perkelas, x="kelas", y="nilai", palette="plasma")
plt.title(f"Score average per kelas ({selected_mapel})")
plt.xlabel("Kelas (king)")
plt.ylabel("Score Average")
plt.ylim(0,100)
plt.show()
st.pyplot(plt.gcf())
plt.close()