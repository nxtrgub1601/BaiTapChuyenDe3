import matplotlib.pyplot as plt
import numpy as np

# Tạo figure và subplot
fig = plt.figure()
ax = fig.add_subplot(1, 1, 1)

# Vẽ dữ liệu
data = np.random.randn(1000).cumsum()
ax.plot(data,)

# Vạch chia (ticks)
ax.set_xticks([0, 200, 400, 600, 800, 1000])
ax.set_yticks([-20, 0, 20, 40, 60])

# Hiển thị
plt.show()