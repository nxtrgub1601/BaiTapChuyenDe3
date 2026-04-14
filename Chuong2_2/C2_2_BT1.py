import pandas as pd

# Đọc file CSV
df = pd.read_csv("students_performance.csv")

# Hiển thị 5 dòng đầu
print("=== 5 dòng đầu ===")
print(df.head())

# Thông tin dữ liệu
print("\n=== Thông tin dữ liệu ===")
print(df.info())

# Thống kê mô tả
print("\n=== Thống kê mô tả ===")
print(df.describe())