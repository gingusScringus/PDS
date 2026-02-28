import pandas as pd

# 1. load data + data analysis
df = pd.read_csv("student_reg.csv")
print(df.head(5))
df.describe()

# 2. preprocessing (cleansing data)
df = df.dropna()
df = df.drop_duplicates()

# 3. feature / kriteria / X
X = df[["age", "hours_study_per_week", 
        "attendance_rate" , "assignment_score",
        "midterm_score", "final_exam_score", 
        "extracurricular_hours", "sleep_hours",
        "internet_access", "previous_failures"]]
Y = df["is_pass"]

# 4. split
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2)

# feature scaling supaya semua kriteria memiliki skala yang sama
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = LogisticRegression(max_iter=500)
model.fit(X_train, Y_train) # training berdasarkan data train

Y_pred = model.predict(X_test) # prediksi

import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, ConfusionMatrixDisplay

# 5. evaluasi
accuracy = accuracy_score(Y_test, Y_pred)
print(f"Accuracy: \n{accuracy}")

report = classification_report(Y_test, Y_pred)
print(f"Classification Report: \n{report}")

confusion = confusion_matrix(Y_test, Y_pred)
print(f"Confusion Matrix: \n{confusion}")

confusion_display = ConfusionMatrixDisplay(confusion_matrix=confusion)
confusion_display.plot()
plt.show()

coef = model.coef_[0]
# error = mean_absolute_error(Y_test, Y_pred)
print(f"w Coefficient: \n{coef}")
print(f"b Intercept: \n{model.intercept_}")
# print(f"Mean Absolute Error: {error}")