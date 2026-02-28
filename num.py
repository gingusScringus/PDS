score = [80, 90, 75, 100]

total = 0
for i in range(0, len(score)):
    total = total + score[i]

average = total / len(score)
print("Average: ", average)

import numpy as np
npverage = np.mean(score)
print("Average with NumPy: ", npverage)
