import pandas as pd
import matplotlib.pyplot as plt
# Đọc file
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")

# Xóa khoảng trắng tên cột
df.columns = df.columns.str.strip()

# Nếu chưa có Grade thì tạo từ Score
if 'Grade' not in df.columns:
    def xep_loai(score):
        if score >= 8:
            return 'Giỏi'
        elif score >= 6.5:
            return 'Khá'
        elif score >= 5:
            return 'Trung bình'
        else:
            return 'Yếu'
    df['Grade'] = df['Score'].apply(xep_loai)

# Đếm số lượng theo Grade
grade_count = df['Grade'].value_counts()
# Vẽ biểu đồ
grade_count.plot(kind='bar')
plt.title("Số lượng sinh viên theo Grade")
plt.xlabel("Grade")
plt.ylabel("Số lượng")
plt.show()

print(grade_count)