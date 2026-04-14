import numpy as np

scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])

# 1. Vector trung bình từng môn (theo cột)
mean_col = np.mean(scores, axis=0)
print("Vector trung bình từng môn:", mean_col)
# 2. Vector độ lệch chuẩn từng môn
std_col = np.std(scores, axis=0)
print("Vector độ lệch chuẩn từng môn:", std_col)
# 3. Chuẩn hóa Z-score bằng broadcasting
z_scores = (scores - mean_col) / std_col
print("Ma trận chuẩn hóa bằng broadcasting:\n",z_scores)
# 4. In ma trận chuẩn hóa (làm tròn 2 số)
print("Ma trận Z-score làm tròn 2 chữ số thập phân:\n",np.round(z_scores, 2))
# 5. Kiểm tra trung bình từng cột sau chuẩn hóa
print("TB các cột sau chuẩn hóa:\n",np.mean(z_scores, axis=0))
# MỞ RỘNG: Chuẩn hóa về khoảng [0,1]
min_col = np.min(scores, axis=0)
max_col = np.max(scores, axis=0)
minmax_scores = (scores - min_col) / (max_col - min_col)
print("\nChuẩn hóa Min-Max [0,1]:\n",np.round(minmax_scores, 2))