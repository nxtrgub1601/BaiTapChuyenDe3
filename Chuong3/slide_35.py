import matplotlib.pyplot as plt
import pandas as pd

# Dữ liệu
data = {
    'tháng': [1, 2, 3, 4, 5, 6],
    'Doanh số': [300, 350, 600, 700, 400, 500]
}

df = pd.DataFrame(data)

# Vẽ biểu đồ cột ngang
plt.barh(df['tháng'], df['Doanh số'],
         color='skyblue',
         edgecolor='black',
         linewidth=2)

# 👉 Hiển thị giá trị trên cột
for x, y in zip(df['Doanh số'], df['tháng']):
    plt.text(x + 10, y, str(x), va='center')

# Tiêu đề và nhãn
plt.title('Đồ thị cột ngang Doanh số 6 tháng đầu năm')
plt.xlabel('Doanh số')
plt.ylabel('Tháng')

plt.show()