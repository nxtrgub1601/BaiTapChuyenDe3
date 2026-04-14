import matplotlib.pyplot as plt
import numpy as np

# Tạo dữ liệu điểm (demo)
np.random.seed(0)
scores = np.random.normal(6.5, 1.5, 1000)

# Vẽ histogram
counts, bins, patches = plt.hist(
    scores,
    bins=10,
    color='skyblue',
    edgecolor='black'
)

# 👉 Hiển thị số lượng trên từng cột
for count, bin_left, bin_right in zip(counts, bins[:-1], bins[1:]):
    x = (bin_left + bin_right) / 2  # vị trí giữa cột
    plt.text(x, count, int(count), ha='center', va='bottom')

# Tiêu đề và nhãn
plt.title('Histogram phổ điểm thi THPT')
plt.xlabel('Điểm')
plt.ylabel('Số thí sinh')

plt.show()