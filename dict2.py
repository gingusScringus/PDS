import menu as m

siswa = []

while True:
    m.print_menu()
    menu = input("enter: ")
    if menu == "1":
        m.input_siswa(siswa)
    elif menu == "2":
        m.tampil_siswa(siswa)
    elif menu == "3":
        m.cari_siswa(siswa)
    elif menu == "4":
        m.hapus_siswa(siswa)
    elif menu == "5":
        break