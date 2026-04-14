import numpy as np
A = np.array([
    [2, 1],
    [1, 3]
])
B = np.array([
    [4, 2],
    [1, 5]
])
# 1. A + B
print("A + B =\n", A + B)
# 2. A - B
print("A - B =\n", A - B)
# 3. Tích ma trận
print("A @ B =\n", A @ B)
# 4. Định thức của A
det_A = np.linalg.det(A)
print("det(A) =", round(det_A, 2))
# 5. Ma trận nghịch đảo của A
inv_A = np.linalg.inv(A)
print("A^-1 =\n", np.round(inv_A, 2))
# 6. Giải hệ phương trình
b = np.array([5, 7])
solution = np.linalg.solve(A, b)
print("Nghiệm hệ phương trình [x, y] =", np.round(solution, 2))
# kiểm tra lại nghiệm
check = A @ solution
print("Kiểm tra A @ nghiệm =", np.round(check, 2))