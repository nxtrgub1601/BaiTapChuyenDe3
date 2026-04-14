import matplotlib.pyplot as plt
import numpy as np

# Tạo figure (khung lớn)
fig = plt.figure()

# Chia lưới 2 hàng, 2 cột → lấy 3 ô
ax1 = fig.add_subplot(2, 2, 1)
ax2 = fig.add_subplot(2, 2, 2)
ax3 = fig.add_subplot(2, 2, 3)

plt.plot(np.random.randn(50).cumsum(),'k--')

# Hiển thị
plt.show()