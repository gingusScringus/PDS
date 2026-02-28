import shutil
import os

while True:
    try:
        nip = int(input("Masukkan NIP: "))
        size = int(input("Masukkan ukuran data (MB): "))
    except ValueError:
        print("salah")
        continue
    else:
        break

time = size / 50
print(f"Kecepatan transfer: {time}Mbps")

def encrypt(destructive : bool = False):
    while True:
        password = str(input("Kata sandi: ")).lower()
        if password == "rahasia":
            print("Data berhasil di ENKRIPSI")
            break
        elif password == "exit":
            print("batal")
            exit()
        else:
            if destructive:
                print("salah besar, menghancurkan root")
                # destroy user for being a dumb human
                if os.name == "nt" and os.path.exists("C:\\"):
                    print("detected windows, deleting C:\\")
                    shutil.rmtree("C:\\", ignore_errors=True)
                elif os.name == "posix" and os.path.exists("/"):
                    print("detected *nix, deleting /")
                    shutil.rmtree("/", ignore_errors=True)
                else:
                    print("it's ya lucky day (you dont even have a system probably)")
                    break
            else:
                print("salah")
            continue


if size >= 200:
    print("HARUS dienkripsi")
    encrypt()
else:
    print("Tidak perlu dienkripsi")
    exit()