import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

import matplotlib.pyplot as plt

# 1. load data + analysis data
df = pd.read_csv("ml_score.csv")
print(df.head())
print(df.describe())

# 2. preprocessing (cleansing, etc)
df = df.drop_duplicates()
df = df.dropna()

# 3. feature selection
X = df[["attendance", "assignment_score", "mid_exam", "study_hours", "sleep_hours"]] # independent variable/criteria/feature
Y = df[["nilai_final"]] # dependent variable/value to predict/target

# 5. split data into training data (80%) and testing data (20%)
# 50 data, 40 for training data (seen by machine), rest 10 of data as the testing data (not seen by machine)
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2)

# 5. train (supervised learning)
model = LinearRegression()
model.fit(X_train,Y_train)

# 6. eval
# y = wx + b
# y = w1x + w2x + w3x + ... + b
Y_pred = model.predict(X_test)
error = mean_absolute_error(Y_test, Y_pred)
print(f"w Coefficient: {model.coef_[0]}")
print(f"b Intercept: {model.intercept_}")
print(f"Mean Absolute Error: {error}")

# w Coefficient: [0.91090375]
# b Intercept: [7.60838777]
# Mean Absolute Error: 1.4538561603594258
# y = 0.91x + 7.61

plt.plot(df["student_id"], df["nilai_final"])
plt.title("pendongoan")
plt.show()