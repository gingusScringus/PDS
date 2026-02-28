import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# 1. load data + analysis data
df_original = pd.read_csv("os_worldwide_update_may_2025.csv")
df_original["Date"] = pd.to_datetime(df_original["Date"])
df = df_original[df_original["Date"] >= "2017"].copy()
print(df.head())
print(df.describe())

# 2a. preprocessing (cleansing, etc) 
df["Windows"] = df["Windows"].clip(1, 100)

# 2b. convert data into readable format the ml can read (gpt assisted)
df = df[df["Date"] >= "2017"].copy() # limit data because of the huge dip before 2015
df["Date"] = pd.to_datetime(df["Date"]) # convert to readable datetime
df["time_index"] = (df["Date"] - df["Date"].min()).dt.days # subtract latest date with minimum date in days for time index
#print(df["Date"])

# 3. feature selection just for x
X = df[["time_index"]] # independent variable/criteria/feature
X_train, X_test = train_test_split(X, test_size=0.2, shuffle=False)

# 4. Windows prediction

# 4a. feature selection
Y_win = df["Windows"] # dependent variable/value to predict/target
Y_win_train, Y_win_test = train_test_split(Y_win, test_size=0.2, shuffle=False)

# 4b. train (supervised learning)
model_win = LinearRegression()
model_win.fit(X_train,Y_win_train)

# 4c. eval

Y_win_pred = model_win.predict(X_test)
win_error = mean_absolute_error(Y_win_test, Y_win_pred)
print("WINDOWS PREDICTION:")
print("="*40)
print(f"w Coefficient: {model_win.coef_[0]}")
print(f"b Intercept: {model_win.intercept_}")
print(f"Mean Absolute Error: {win_error}")
print(f"Correlation: {df["Windows"].corr(df["time_index"])}")
print(f"Training R2: {model_win.score(X_train, Y_win_train)}")
print(f"Testing R2: {model_win.score(X_test, Y_win_test)}")
print("="*40)
print("")

# 5. Android prediction

# 5a. feature selection
Y_droid = df["Android"] # dependent variable/value to predict/target
Y_droid_train, Y_droid_test = train_test_split(Y_droid, test_size=0.2, shuffle=False)

# 5b. train (supervised learning)
model_droid = LinearRegression()
model_droid.fit(X_train,Y_droid_train)

# 5c. eval

Y_droid_pred = model_droid.predict(X_test)
droid_error = mean_absolute_error(Y_droid_test, Y_droid_pred)
print("ANDROID PREDICTION:")
print("="*40)
print(f"w Coefficient: {model_droid.coef_[0]}")
print(f"b Intercept: {model_droid.intercept_}")
print(f"Mean Absolute Error: {droid_error}")
print(f"Correlation: {df["Android"].corr(df["time_index"])}")
print(f"Training R2: {model_droid.score(X_train, Y_droid_train)}")
print(f"Testing R2: {model_droid.score(X_test, Y_droid_test)}")
print("="*40)
print("")

# 6. predict future dates (somewhat made by ai)
last_day = df["time_index"].max()
last_date = df["Date"].max()
future_dates = [last_date + pd.DateOffset(days=i*30) for i in range(1, 123)] # counts out to 10 years from last date

# for windows:
future_win_days = [last_day + (i * 30) for i in range(1, 123)]  # same but with days
future_win_pred = model_win.predict(pd.DataFrame(future_win_days, columns=["time_index"])) # predict with future days

# for android:
future_droid_days = [last_day + (i * 30) for i in range(1, 123)]  # same but with days
future_droid_pred = model_droid.predict(pd.DataFrame(future_droid_days, columns=["time_index"])) # predict with future days


# 7. prediction

# original data for comparison
plt.figure(figsize=(12, 5))
plt.plot(df_original["Date"], df_original["Windows"], label="Windows", color="blue")
plt.plot(df_original["Date"], df_original["Android"], label="Android", color="green")
plt.title("WinDroid Market Share Over Time (original)")
plt.legend()
plt.savefig('market_og.png')
plt.show()

# actual prediction
plt.figure(figsize=(12, 5))
plt.plot(df["Date"], df["Windows"], label="Windows", color="blue")
plt.plot(df["Date"], df["Android"], label="Android", color="green")
plt.plot(future_dates, future_win_pred, "--", label="Windows Prediction", color="cyan")
plt.plot(future_dates, future_droid_pred, "--", label="Android Prediction", color="lime")
plt.axvline(x=df["Date"].iloc[len(X_train)], color="red", linestyle=":", label="Train/Test split") # iterate on X_train to find out where did the model stopped learning (past this is the testing)
plt.title("WinDroid Market Share Over Time")
plt.legend()
plt.savefig('market_pred.png')
plt.show()
