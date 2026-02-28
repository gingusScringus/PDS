siswa = ["Andi", "Budi", "Clara", "Doni", "Franco", "Azriel"]
nilai = [100, 90, 95, 88, 60, 50]
try:
    print(siswa)
    print(siswa[1])
    print(siswa[-1])
    print(siswa[15])
    print("="*10)
except IndexError:
    pass

for i in range(0,len(siswa)):
    print(siswa[i])

print("="*10)
siswa = []

while True:
    print("Program PenDaftaran Siswa (PPDS)")
    print("1. Input data")
    print("2. List siswa")
    print("3. Cari siswa")
    print("4. Hapus siswa")
    print("5. Keluar")
    menu = input("Pilih menu: ")

    if menu == "1":
        nama = input("Masukkan nama siswa: ")
        siswa.append(nama)
    elif menu == "2":
        for i in range(0, len(siswa)):
            print(siswa[i])
    elif menu == "3":
        cari = input("Masukkan nama siswa: ")
        if cari in siswa:
            print("Siswa ditemukan")
        else:
            print("Siswa tidak ditemukan")
    elif menu == "4":
        hapus = input("Masukkan nama siswa: ")
        if hapus in siswa:
            siswa.remove(hapus)
            print("Siswa berhasil dihapus")
        else:
            print("Siswa tidak ditemukan")
    elif menu == "5":
        break
    else:
        print("Muhammad Salah")