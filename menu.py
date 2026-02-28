def print_menu():
    print("1. Add")
    print("2. List")
    print("3. Search")
    print("4. Delete")
    print("5. Exit")

def input_siswa(siswa):
        name_val = input("Name: ")
        score_val = input("Score: ")
        phone_val = input("Phone: ")
        data = {
            "name" : name_val,
            "score" : int(score_val),
            "phone" : phone_val
        }
        siswa.append(data)

def tampil_siswa(siswa):
    for i in range(0, len(siswa)):
        d = siswa[i]
        print(d["name"], d["score"], d["phone"])
        input("enter to continue")

def cari_siswa(siswa):
    #a. input nama yang dicari
    search = input("Enter your name: ").lower()
    #b. cari namanya didalam list siswa
    found = False
    d = None
    for j in range(0, len(siswa)):
        d = siswa[j]
        name = d["name"].lower()
        if search == name:
            found = True
            print(f"Score: {d["score"]}, Phone: {d["phone"]}")
            break
    if not found:
        print("not found")

def hapus_siswa(siswa):
    #a. input nama yang dicari
    search = input("Enter your name: ").lower()
    #b. cari namanya didalam list siswa
    found = False
    d = None
    for j in range(0, len(siswa)):
        d = siswa[j]
        name = d["name"].lower()
        if search == name:
            found = True
            break
    if not found:
        print("not found")
    else:
        siswa.remove(d)
        print("deleted")