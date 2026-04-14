import matplotlib.pyplot as plt
import pandas as pd

# Đọc file CSV (chỉnh lại đường dẫn nếu cần)
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")
# Bar chart theo City
df['City'].value_counts().plot(kind='bar')
plt.title("Số lượng sinh viên theo City")
plt.xlabel("City")
plt.ylabel("Số lượng")
plt.show()

# Bar chart theo Class
df['Class'].value_counts().plot(kind='bar', color='orange')
plt.title("Số lượng sinh viên theo Class")
plt.xlabel("Class")
plt.ylabel("Số lượng")
plt.show()