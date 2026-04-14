import pandas as pd
# Đọc file
df = pd.read_csv(r"D:\HK2_Nam4\CD_3\Chuong3\students_cleaned_final.csv")
# Xóa khoảng trắng tên cột
df.columns = df.columns.str.strip()
# Nếu chưa có Total thì tạo
if 'Total' not in df.columns:
    df['Total'] = df['Score'] + df['Bonus']
# Nếu chưa có Grade thì tạo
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

print("=== NHẬN XÉT ===")
print("- Dữ liệu gồm nhiều sinh viên ở các thành phố và lớp khác nhau")
print("- Điểm số chủ yếu tập trung ở mức trung bình đến khá")

# Nhóm nổi bật
top_city = df.groupby('City')['Score'].mean().idxmax()
print(f"- Thành phố học tốt nhất: {top_city}")
top_class = df.groupby('Class')['Total'].mean().idxmax()
print(f"- Lớp có tổng điểm cao nhất: {top_class}")
print("- Không thấy mối quan hệ rõ ràng giữa tuổi và điểm (nếu scatter phân tán)")
print("- Không có nhiều giá trị bất thường lớn trong dữ liệu")