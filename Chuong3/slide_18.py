import matplotlib.pyplot as plt
import numpy as np

# Tạo dữ liệu
data = np.random.randn(1000).cumsum()

# Tạo figure và subplot
fig = plt.figure()
ax = fig.add_subplot(1, 1, 1)

# Vẽ biểu đồ
ax.plot(data)

# Vạch chia trục X
ax.set_xticks([0, 250, 500, 750, 1000])

# Nhãn cho vạch chia
ax.set_xticklabels(
    ['one', 'two', 'three', 'four', 'five'],
    rotation=30,
    fontsize='small'
)

# Tiêu đề
ax.set_title('My first matplotlib plot')

# Nhãn trục X
ax.set_xlabel('Stages')

# Hiển thị
plt.show()