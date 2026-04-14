import pandas as pd
import matplotlib.pyplot as plt

# Đọc file
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")

# Vẽ scatter
plt.scatter(df['Age'], df['Score'])
plt.title("Age vs Score")
plt.xlabel("Age")
plt.ylabel("Score")
plt.show()