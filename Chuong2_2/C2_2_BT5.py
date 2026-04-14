import pandas as pd
df = pd.read_csv("students_performance.csv")

# Ép kiểu
df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
# Xử lý missing
df["Score"] = df["Score"].fillna(df["Score"].mean())
# Chuẩn hóa dữ liệu
df["City"] = df["City"].str.strip().str.upper()
df["Class"] = df["Class"].str.strip().str.upper()
# Feature Engineering
df["Total"] = df["Score"] + df["Bonus"]

# Phân tích
print("Mean Score theo City")
print(df.groupby("City")["Score"].mean())
print("\nSố lượng theo City")
print(df.groupby("City")["ID"].count())
print("\nMean theo Class")
print(df.groupby("Class")["Score"].mean())
print("\nMax theo Class")
print(df.groupby("Class")["Score"].max())
print("\nTop 3 Total")
print(df.sort_values(by="Total", ascending=False).head(3))