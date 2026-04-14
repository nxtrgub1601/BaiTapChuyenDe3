import matplotlib.pyplot as plt
from numpy.random import randn

# Tạo figure và subplot
fig = plt.figure()
ax = fig.add_subplot(1, 1, 1)

# Vẽ 3 đường với style khác nhau
ax.plot(randn(1000).cumsum(), 'k', label='one')     # nét liền
ax.plot(randn(1000).cumsum(), 'k--', label='two')   # nét đứt
ax.plot(randn(1000).cumsum(), 'k.', label='three')  # dạng chấm

# Hiển thị chú thích
ax.legend()

# (tuỳ chọn) tiêu đề
ax.set_title("Multiple Line Plot")

plt.show()