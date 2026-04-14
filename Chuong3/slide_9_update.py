import matplotlib.pyplot as plt
import numpy as np
#Tạo dữ liêuj
data = np.arange(10)
#Tạo Figure
plt.figure()
# Vẽ biểu đồ
plt.plot(data)
# Caption giống sách
plt.figtext(0.5,0.01,"Figure 9-1. Simple line plot",
            ha='center', fontsize=9, style='italic')
#Lưu ra file PNG
plt.savefig('figuer_9_1.png', dpi=300, bbox_inches='tight')
#Hiển thị
plt.show()