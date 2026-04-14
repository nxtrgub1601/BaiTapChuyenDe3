import pandas as pd
import matplotlib.pyplot as plt

# Đọc file
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")

# Vẽ histogram
plt.hist(df['Score'], bins=10, edgecolor='black')
plt.title("Phân bố điểm Score")
plt.xlabel("Score")
plt.ylabel("Số lượng")
plt.show()