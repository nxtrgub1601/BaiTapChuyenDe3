import matplotlib.pyplot as plt

# Dữ liệu mẫu
x = [1, 2, 3, 4, 5]
y = [2, 4, 1, 5, 3]

# Vẽ biểu đồ với tùy chỉnh
plt.plot(
    x, y,
    color='r',        # 🔴 Màu đỏ (có thể dùng 'red')
    marker='o',       # ⚪ Dấu tròn
    linestyle='--'    # Nét đứt
)

plt.title("Ví dụ tùy chỉnh biểu đồ")
plt.xlabel("Trục X")
plt.ylabel("Trục Y")

plt.show()