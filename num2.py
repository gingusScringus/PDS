import os
import numpy as np

score = []

def clearterm():
    os.system("cls" if os.name == "nt" else "clear")

clearterm()

while True:
    
    print("="*20)
    print("1. Input score")
    print("2. Statistics")
    print("3. Exit")

    menu = int(input("Enter:"))
    clearterm()
    if menu == 1:
        ascore = int(input("Enter score: "))
        score.append(ascore)
        print("Score added")
    elif menu == 2:
        if any(score):
            avg = np.average(score)
            sum = np.sum(score)
            min = np.min(score)
            max = np.max(score)
            std = np.std(score)
            print("Avg: ", avg)
            print("Sum: ", sum)
            print("Min: ", min)
            print("Max: ", max)
            print("Std: ", std)
        else:
            print("No score found")
    elif menu == 3:
        break
    else:
        print("invalid")