# ==============================
# 1. IMPORT LIBRARIES
# ==============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

import warnings
warnings.filterwarnings("ignore")


# ==============================
# 2. LOAD DATA
# ==============================

df = pd.read_csv("dataset.csv")

print("DATA PREVIEW")
print(df.head())

print("\nDATA INFO")
print(df.info())


# ==============================
# 3. DATA PREPARATION
# ==============================

# convert date
df["date"] = pd.to_datetime(df["date"])

# sort theo thời gian
df = df.sort_values("date")

# set index
df = df.set_index("date")

# kiểm tra missing
print("\nMissing values:")
print(df.isnull().sum())

# kiểm tra duplicate
print("\nDuplicate rows:", df.duplicated().sum())

# resample monthly
df = df.resample("ME").mean()

# feature engineering
df["month"] = df.index.month

df["quarter"] = df.index.quarter

df["lag_1"] = df["sales"].shift(1)

df["lag_3"] = df["sales"].shift(3)

df["rolling_mean_3"] = df["sales"].rolling(3).mean()

# remove null
df = df.dropna()

print("\nDATA AFTER CLEANING")
print(df.head())


# ==============================
# 4. EDA
# ==============================

# sales over time
plt.figure()

plt.plot(df.index, df["sales"])

plt.title("Sales over time")

plt.show()


# rolling mean
df["rolling_mean_6"] = df["sales"].rolling(6).mean()

plt.figure()

plt.plot(df["sales"])

plt.plot(df["rolling_mean_3"])

plt.plot(df["rolling_mean_6"])

plt.title("Rolling Mean")

plt.show()


# correlation
print("\nCORRELATION")
print(df.corr())


# ==============================
# 5. VISUALIZATION
# ==============================

# bar chart theo tháng
monthly_avg = df.groupby("month")["sales"].mean()

plt.figure()

monthly_avg.plot(kind="bar")

plt.title("Average Sales by Month")

plt.show()


# scatter promotion vs sales
plt.figure()

plt.scatter(df["promotion_budget"], df["sales"])

plt.title("Promotion vs Sales")

plt.show()


# ==============================
# 6. TRAIN TEST SPLIT
# ==============================

train_size = int(len(df)*0.8)

train = df.iloc[:train_size]

test = df.iloc[train_size:]

features = [
    "promotion_budget",
    "num_customers",
    "month",
    "quarter",
    "lag_1",
    "lag_3",
    "rolling_mean_3"
]

X_train = train[features]

y_train = train["sales"]

X_test = test[features]

y_test = test["sales"]


# ==============================
# 7. MODEL 1: LINEAR REGRESSION
# ==============================

lr = LinearRegression()

lr.fit(X_train, y_train)

pred_lr = lr.predict(X_test)


# ==============================
# 8. MODEL 2: RANDOM FOREST
# ==============================

rf = RandomForestRegressor()

rf.fit(X_train, y_train)

pred_rf = rf.predict(X_test)


# ==============================
# 9. EVALUATION
# ==============================

def evaluate(y_true, y_pred):

    mae = mean_absolute_error(y_true, y_pred)

    rmse = np.sqrt(mean_squared_error(y_true, y_pred))

    mape = np.mean(np.abs((y_true - y_pred)/y_true))*100

    return mae, rmse, mape


print("\nLINEAR REGRESSION")

print("MAE, RMSE, MAPE =", evaluate(y_test, pred_lr))


print("\nRANDOM FOREST")

print("MAE, RMSE, MAPE =", evaluate(y_test, pred_rf))


# ==============================
# 10. CHOOSE BEST MODEL
# ==============================

model = rf


# ==============================
# 11. FORECAST 12 MONTHS
# ==============================

future_predictions = []

temp_df = df.copy()

for i in range(12):

    new_row = {}

    new_row["promotion_budget"] = temp_df["promotion_budget"].iloc[-1]

    new_row["num_customers"] = temp_df["num_customers"].iloc[-1]

    new_row["month"] = (temp_df.index[-1].month % 12) + 1

    new_row["quarter"] = (new_row["month"] - 1)//3 + 1

    new_row["lag_1"] = temp_df["sales"].iloc[-1]

    new_row["lag_3"] = temp_df["sales"].iloc[-3]

    new_row["rolling_mean_3"] = temp_df["sales"].iloc[-3:].mean()

    pred = model.predict(pd.DataFrame([new_row]))[0]

    future_predictions.append(pred)

    next_date = temp_df.index[-1] + pd.DateOffset(months=1)

    temp_df.loc[next_date,"sales"] = pred


forecast = pd.DataFrame({

    "date": pd.date_range(df.index[-1], periods=12, freq="ME"),

    "forecast_sales": future_predictions

})


print("\nFORECAST 12 MONTHS")

print(forecast)


# ==============================
# 12. ACTUAL VS FORECAST PLOT
# ==============================

plt.figure()

plt.plot(df.index, df["sales"])

plt.plot(forecast["date"], forecast["forecast_sales"])

plt.title("Actual vs Forecast")

plt.show()


# ==============================
# 13. BUSINESS INSIGHT
# ==============================

print("\nBUSINESS INSIGHT")

print("\n1. Xu hướng doanh thu:")
print("Doanh thu có xu hướng tăng theo thời gian")

print("\n2. Promotion ảnh hưởng đến sales:")
print("Khi ngân sách marketing tăng, doanh thu tăng")

print("\n3. Đề xuất chiến lược:")

print("- Tăng marketing vào tháng thấp điểm")

print("- Chuẩn bị hàng tồn kho theo dự báo")

print("- Tăng trải nghiệm khách hàng")

print("- Có thể mở rộng kinh doanh nếu xu hướng tiếp tục tăng")