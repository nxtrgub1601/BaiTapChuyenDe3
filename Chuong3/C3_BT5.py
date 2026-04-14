import pandas as pd
import matplotlib.pyplot as plt

# Đọc file
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")

# Tính trung bình
mean_score_city = df.groupby('City')['Score'].mean()

# Vẽ biểu đồ
mean_score_city.plot(kind='bar')
plt.title("Mean Score theo City")
plt.xlabel("City")
plt.ylabel("Điểm trung bình")
plt.show()

print(mean_score_city)