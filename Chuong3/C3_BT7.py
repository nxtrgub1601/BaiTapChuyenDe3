import pandas as pd
import matplotlib.pyplot as plt

# Đọc file
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")

# Xóa khoảng trắng tên cột
df.columns = df.columns.str.strip()

# Nếu chưa có Total thì tạo
if 'Total' not in df.columns:
    df['Total'] = df['Score'] + df['Bonus']

# Tính trung bình
mean_total_class = df.groupby('Class')['Total'].mean()

# Vẽ biểu đồ
mean_total_class.plot(kind='bar')
plt.title("Mean Total theo Class")
plt.xlabel("Class")
plt.ylabel("Total trung bình")
plt.show()

print(mean_total_class)