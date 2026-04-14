import matplotlib.pyplot as plt
import pandas as pd

# Tạo dữ liệu
data = {
    'tháng': [1, 2, 3, 4, 5, 6],
    'Doanh số': [300, 350, 600, 700, 400, 500]
}

# Tạo DataFrame
df = pd.DataFrame(data)

# Vẽ biểu đồ
plt.plot(df['tháng'], df['Doanh số'], label='Đồ thị đường')

# Tiêu đề và nhãn
plt.title('Đồ thị doanh số 6 tháng đầu năm')
plt.xlabel('Trục X')
plt.ylabel('Trục Y')

# Hiển thị chú thích
plt.legend()

# Hiển thị biểu đồ
plt.show()