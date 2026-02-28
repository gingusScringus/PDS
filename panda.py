import pandas as pd

csv = pd.read_csv("score.csv")

print(csv.head())
print(csv.tail(5))

avg = csv["Score"].mean()
sum = csv["Score"].sum()
min = csv["Score"].min()
max = csv["Score"].max()
std = csv["Score"].std()

print("Avg: ", avg)
print("Sum: ", sum)
print("Min: ", min)
print("Max: ", max)
print("Std: ", std)

print("="*20)
print(csv.describe())