import pandas as pd
df = pd.read_csv("students_performance.csv")

# 1. Ép kiểu
df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
# 2. Xử lý missing (FIX inplace)
df["Score"] = df["Score"].fillna(df["Score"].mean())
# 3. Tạo Total
df["Total"] = df["Score"] + df["Bonus"]
# 4. Chuẩn hóa Score
df["Score_norm"] = (df["Score"] - df["Score"].min()) / (df["Score"].max() - df["Score"].min())

print(df)