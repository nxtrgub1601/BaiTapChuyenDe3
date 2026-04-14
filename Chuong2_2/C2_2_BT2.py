import pandas as pd
# Đọc dữ liệu
df = pd.read_csv("students_performance.csv")
# 1. Ép kiểu dữ liệu
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
# 2. Chuẩn hóa trước
df["Name"] = df["Name"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.upper()
df["Class"] = df["Class"].str.strip().str.upper()
# 3. Xử lý missing
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Score"] = df["Score"].fillna(df["Score"].mean())
df["City"] = df["City"].fillna("UNKNOWN")
# 4. Xóa trùng (bỏ ID)
df = df.drop_duplicates(subset=["Name", "Age", "Score", "City", "Bonus", "Class"])
# 5. Kiểm tra lại
print(" Số giá trị thiếu")
print(df.isnull().sum())
print("\n Số dòng trùng")
print(df.duplicated().sum())
print("\n Data sau khi xử lý")
print(df)