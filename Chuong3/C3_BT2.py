import pandas as pd

# Đọc file CSV (chỉnh lại đường dẫn nếu cần)
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")

# ===== Số lượng sinh viên theo City =====
city_count = df['City'].value_counts()

print("=== Số lượng sinh viên theo City ===")
print(city_count)

# ===== Số lượng sinh viên theo Class =====
class_count = df['Class'].value_counts()

print("\n=== Số lượng sinh viên theo Class ===")
print(class_count)