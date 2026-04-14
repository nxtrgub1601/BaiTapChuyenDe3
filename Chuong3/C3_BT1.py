import pandas as pd

# Đọc file
df = pd.read_csv("students_cleaned_final.csv")

# Kiểm tra shape
print("Shape:", df.shape)

# Kiểm tra info
print("\nThông tin dữ liệu:")
print(df.info())