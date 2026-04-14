import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Tạo dữ liệu demo (điểm thi)
np.random.seed(0)
data = {
    'Điểm thi': np.random.normal(loc=6.5, scale=1.5, size=1000)
}

df = pd.DataFrame(data)

# Vẽ histogram
plt.hist(df['Điểm thi'],
         bins=20,
         color='skyblue',
         edgecolor='black')

# Tiêu đề và nhãn
plt.title('Phổ điểm thi THPT (Demo)')
plt.xlabel('Điểm')
plt.ylabel('Số thí sinh')

plt.show()