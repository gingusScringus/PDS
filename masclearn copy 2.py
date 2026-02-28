import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

import matplotlib.pyplot as plt

# 1. load data + analysis data
df = pd.read_csv("os_worldwide_update_may_2025.csv")
print(df.head())
print(df.describe())

# 2a. preprocessing (cleansing, etc) 
df["Windows"] = df["Windows"].clip(1, 100)

# 2b. convert data into readable format the ml can read (gpt assisted)
df = df[df["Date"] >= "2017"].copy() # limit data because of the huge dip before 2015
df["Date"] = pd.to_datetime(df["Date"]) # convert to readable datetime
df["time_index"] = (df["Date"] - df["Date"].min()).dt.days # subtract latest date with minimum date in days for time index
#print(df["Date"])

# 3. feature selection
X = df[["time_index"]] # independent variable/criteria/feature
Y = df["Windows"] # dependent variable/value to predict/target

# 5. split data into training data (80%) and testing data (20%)
# 50 data, 40 for training data (seen by machine), rest 10 of data as the testing data (not seen by machine)
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, shuffle=False)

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

print(f"Correlation: {df["Windows"].corr(df["time_index"])}")
print(f"Training R2: {model.score(X_train, Y_train)}")
print(f"Testing R2: {model.score(X_test, Y_test)}")
print(df["time_index"].corr(df["Android"]))

# predict future dates (somewhat made by ai)
last_day = df["time_index"].max()
last_date = df["Date"].max()
future_dates = [last_date + pd.DateOffset(days=i*30) for i in range(1, 123)] # counts out to 10 years from last date
future_days = [last_day + (i * 30) for i in range(1, 123)]  # same but with days
future_pred = model.predict(pd.DataFrame(future_days, columns=["time_index"])) # train with future days

plt.figure(figsize=(12, 5))
plt.plot(df["Date"], df["Windows"], label="Actual")
plt.plot(df["Date"], df["Android"], label="Android", color="green")
plt.plot(future_dates, future_pred, "--", label="Predicted future", color="orange")
plt.axvline(x=df["Date"].iloc[len(X_train)], color="red", linestyle=":", label="Train/Test split") # iterate on X_train to find out where did the model stopped learning (past this is the testing)
plt.title("WinDroid Market Share Over Time")
plt.legend()
plt.show()
