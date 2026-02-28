import pandas as pd

from sklearn.model_selection import train_test_split,  KFold
from sklearn.tree import DecisionTreeRegressor, export_text, plot_tree
from sklearn.metrics import mean_absolute_error

# 1. load + analysis data
df = pd.read_csv("decision_tree_regression.csv")
print(df.head())
print(df.describe())

# 2. cleansing
df = df.drop_duplicates()
df = df.dropna()
df["hours_study_per_week"] = pd.to_numeric(df["hours_study_per_week"], errors="coerce")
df["attendance_pct"] = pd.to_numeric(df["attendance_pct"], errors="coerce")
df["assignment_score"] = pd.to_numeric(df["assignment_score"], errors="coerce")
df["final_exam_score"] = pd.to_numeric(df["final_exam_score"], errors="coerce")

df["attendance_pct"] = df["attendance_pct"].clip(0, 100)
df["assignment_score"] = df["assignment_score"].clip(0, 100)
df["final_exam_score"] = df["final_exam_score"].clip(0, 100)

# 3. feature selection
X = df[["hours_study_per_week", "attendance_pct", "assignment_score"]]
Y = df[["final_exam_score"]]

# 4. split test
# uncomment for train_test_split
# 80/20 or 70/30 or 85/15
# X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.4) # was 0.2
# use random_state kinda like seed

kf = KFold(n_splits=5, shuffle=True, random_state=42)

# 5. training
# no fold:
#model = DecisionTreeRegressor(max_depth=2) # was 4
#model.fit(X_train, Y_train)

# with fold (including eval):
fold = 1
total_mae_train = 0
total_mae_test = 0
for train_idx, test_idx in kf.split(X):
    X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    Y_train, Y_test = Y.iloc[train_idx], Y.iloc[test_idx]

    model = DecisionTreeRegressor(max_depth=3) # was 4
    model.fit(X_train, Y_train)

    print(f"Fold {fold}")
    print(f"Train data: \n{train_idx}")
    print(f"Test data: \n{test_idx}")
    Y_pred_test = model.predict(X_test)
    mae_test = mean_absolute_error(Y_test, Y_pred_test)
    print(f"Mean Absolute Error (Testing): {mae_test}")

    Y_pred_train = model.predict(X_train)
    mae_train = mean_absolute_error(Y_train, Y_pred_train)
    print(f"Mean Absolute Error (Training): {mae_train}")

    fold = fold + 1
    total_mae_train = total_mae_train + mae_train
    total_mae_test = total_mae_test + mae_test

avg_mae_train = total_mae_train / 5
avg_mae_test = total_mae_test / 5
print(f"Avg MAE test: {avg_mae_test}")
print(f"Avg MAE train: {avg_mae_train}")

# depth determines the level (starts from 0), would affect MAE
# hyperparameter tuning can be max_depth, max_iter
# y = mx + b, linear regression finds weight (m) and bias (b)
# m and b are called parameters

# 6. eval (no fold)

#Y_pred_test = model.predict(X_test)
#mae_test = mean_absolute_error(Y_test, Y_pred_test)
#print(f"Mean Absolute Error (Testing): {mae_test}")

#Y_pred_train = model.predict(X_train)
#mae_train = mean_absolute_error(Y_train, Y_pred_train)
#print(f"Mean Absolute Error (Training): {mae_train}")

# underfit: model failed at learning
    # learning, mae = 5
    # test, mae = 6
# overfit: model succeeded at learning, but failed at testing
    # learning, mae = 2
    # test, mae = 6
# model learns and when tested, the result isn't far off with learning time
    # learning, mae = 3
    # test, mae = 2

# 7. visualisasi tree
tree = export_text(model, feature_names=["hours_study_per_week", "attendance_pct", "assignment_score"])
print(tree)

import matplotlib.pyplot as plt
#plot_tree(model, feature_names=["hours_study_per_week", "attendance_pct", "assignment_score"], filled=False, fontsize=7)
#plt.show()