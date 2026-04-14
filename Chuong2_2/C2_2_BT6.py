import pandas as pd

df = pd.read_csv("students_performance.csv")

# Ép kiểu
df["Score"] = pd.to_numeric(df["Score"], errors="coerce")

# Xử lý missing
df["Score"] = df["Score"].fillna(df["Score"].mean())

# Lọc dữ liệu bất thường
outliers = df[(df["Score"] > 9.5) | (df["Score"] < 5)]

print("Dữ liệu bất thường")
print(outliers)