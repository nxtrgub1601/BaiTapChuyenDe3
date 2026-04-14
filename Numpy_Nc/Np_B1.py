import numpy as np
scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])
#In ra ma trận
print("Ma trận điểm:\n", scores)
#In ra điểm trung bình toàn bộ
print("Điểm trung bình toàn bộ:\n", np.mean(scores))
#In ra điểm trung bình theo từng sinh viên
print("Điểm trun bình theo từng sinh viên:\n", np.mean(scores,axis=1))
#In ra điểm trung bình theo từng môn
print("Điểm trung bình theo từng môn:\n", np.mean(scores,axis=0))
#In ra điểm cao nhất và thấp nhất trong ma trận
print("Điểm cao nhất:\n",np.max(scores))
print("Điểm thấp nhất:\n",np.min(scores))
#In ra độ lệch chuẩn theo từng môn
print("Độ lệch chuẩn theo từng môn:\n",np.std(scores,axis=0))
avg_students = np.mean(scores,axis=1)
#In ra sinh viên có điểm trung bình cao nhất
best_students = np.argmax(avg_students)
print("Sinh viên có điểm trung bình cao nhất là vị trí:",best_students)
print("Điểm TB của sinh viên đó:", avg_students[best_students])
