import matplotlib.pyplot as plt
import pandas as pd

# Tạo dữ liệu
data = {
    'tháng': [1, 2, 3, 4, 5, 6],
    'Doanh số': [300, 350, 600, 700, 400, 500]
}

# Tạo DataFrame
df = pd.DataFrame(data)

# Vẽ biểu đồ cột
plt.bar(df['tháng'], df['Doanh số'],
        color='skyblue',
        edgecolor='black',
        linewidth=2)

# 👉 Hiển thị giá trị trên từng cột
for x, y in zip(df['tháng'], df['Doanh số']):
    plt.text(x, y + 10, str(y), ha='center')

# Tiêu đề và nhãn
plt.title('Đồ thị dạng cột Doanh số 6 tháng đầu năm')
plt.xlabel('Tháng')
plt.ylabel('Doanh số bán hàng')

# Hiển thị
plt.show()