import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Tạo dữ liệu
data = {
    'X': [1, 2, 3, 4, 5],
    'Y': [2, 4, 6, 8, 10]
}

# Tạo DataFrame
df = pd.DataFrame(data)

# Vẽ biểu đồ bằng seaborn
sns.lineplot(x='X', y='Y', data=df, label='Đồ thị đường')

# Tiêu đề và nhãn
plt.title('Đồ thị đường đơn giản từ DataFrame')
plt.xlabel('Trục X')
plt.ylabel('Trục Y')

# Hiển thị legend
plt.legend()

# Hiển thị biểu đồ
plt.show()