import pandas as pd
import matplotlib.pyplot as plt

# PHẦN 1: KIỂM TRA & HIỂU DỮ LIỆU

# đọc file csv
df = pd.read_csv("students_cleaned_final.csv")
# kiểm tra kích thước dữ liệu
print("\nPHẦN 1")
print("Shape:\n", df.shape)
# xem thông tin cột
print("\nInfo:")
df.info()
# kiểm tra giá trị thiếu
print("\nMissing values:\n", df.isnull().sum())
# thống kê mô tả
print("\nDescribe:\n", df.describe())
# tạo cột Total
df["Total"] = df["Score"] + df["Bonus"]
# tạo cột Grade
def classify_grade(x):
    if x >= 9:
        return "A"
    elif x >= 8:
        return "B"
    elif x >= 7:
        return "C"
    else:
        return "D"

df["Grade"] = df["Total"].apply(classify_grade)


# PHẦN 2: PHÂN TÍCH TỔNG QUAN

print("\nPHẦN 2")
# đếm số sinh viên theo thành phố
city_counts = df["City"].value_counts()
print("\nStudents by City:\n", city_counts)
# vẽ biểu đồ cột
plt.figure()
city_counts.plot(kind="bar")

plt.title("Number of Students by City")
plt.xlabel("City")
plt.ylabel("Number of Students")

plt.show()
# đếm số sinh viên theo lớp
class_counts = df["Class"].value_counts()
print("\nStudents by Class:\n", class_counts)

plt.figure()
class_counts.plot(kind="bar")

plt.title("Number of Students by Class")
plt.xlabel("Class")
plt.ylabel("Number of Students")

plt.show()


# PHẦN 3: PHÂN TÍCH ĐIỂM SỐ

print("\nPHẦN 3")

# histogram điểm
plt.figure()

df["Score"].plot(kind="hist")

plt.title("Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")

plt.show()


# PHẦN 4: SO SÁNH NHÓM

print("\nPHẦN 4")
# điểm trung bình theo city
mean_score_city = df.groupby("City")["Score"].mean()
print("\nMean Score by City:\n", mean_score_city)
plt.figure()

mean_score_city.plot(kind="bar")
plt.title("Average Score by City")
plt.xlabel("City")
plt.ylabel("Average Score")

plt.show()

# tổng điểm trung bình theo class
mean_total_class = df.groupby("Class")["Total"].mean()
print("\nMean Total by Class:\n", mean_total_class)

plt.figure()
mean_total_class.plot(kind="bar")

plt.title("Average Total Score by Class")
plt.xlabel("Class")
plt.ylabel("Average Total Score")

plt.show()


# PHẦN 5: PHÂN TÍCH MỐI QUAN HỆ

print("\nPHẦN 5")

# scatter Age vs Score
plt.figure()

plt.scatter(df["Age"], df["Score"])

plt.title("Relationship between Age and Score")
plt.xlabel("Age")
plt.ylabel("Score")

plt.show()


# PHẦN 6: PHÂN TÍCH HỌC LỰC

print("\nPHẦN 6")

# đếm số lượng theo grade
grade_counts = df["Grade"].value_counts()

print("\nGrade Distribution:\n", grade_counts)

plt.figure()

grade_counts.plot(kind="bar")

plt.title("Student Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("Number of Students")

plt.show()


# PHẦN 7: PHÂN TÍCH NÂNG CAO

print("\nPHẦN 7")

# boxplot phát hiện outlier
plt.figure()

df.boxplot(column="Score", by="City")

plt.title("Score Distribution by City")
plt.xlabel("City")
plt.ylabel("Score")

plt.suptitle("")

plt.show()

# correlation
corr = df[["Age","Score","Bonus","Total"]].corr()

print("\nCorrelation Matrix:\n", corr)

# top 5 sinh viên điểm cao
top5 = df.sort_values(by="Total", ascending=False).head(5)

print("\nTop 5 Students:\n", top5)