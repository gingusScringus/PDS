print("hitungkan angka skor")
print("=-" * 40)
score  = int(input("enter score: "))

if score >= 91:
    print("A")
elif score >= 81:
    print("B")
elif score >= 71:
    print("C")
elif score >= 61:
    print("D")
else:
    print("E")
print("=-" * 40)

for i in range (11, 0, -1):
    print(i, " kucing")
    i -= i