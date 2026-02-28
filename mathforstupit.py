# mathforstupit

total = 6
tp = 3
tn = 1
fp = 1
fn = 1

acc = (tp + tn) / total
p = tp / (tp + tn)
r = tp / (tp + fn)
f1 = 2 * p * r / (p + r)

print(f"accuracy : {acc}, which is {round((acc * 100), 1)}%")
print(f"precision: {p}, which is {p * 100}%")
print(f"recall: {r}, which is {r * 100}%")
print(f"f1 score {f1}")