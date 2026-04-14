import pandas as pd
import numpy as np

# Tạo dữ liệu ban đầu
data = {
    "MaSV": ["SV01", "SV02", "SV03", "SV03", "SV05", "SV06", "SV07", "SV08"],
    "Tuoi": [20, 21, 19, 19, None, 22, 35, 20],
    "GioiTinh": ["Nam", "Nữ", "nu", "nu", "Nam", "Nữ", "Nam", None],
    "GioTuHoc": [2.5, 3, None, 4, 2, 10, -1, 3.5],
    "GioMangXaHoi": [4, 5, 3.5, 3.5, 20, 2, 5, None],
    "DiemTB": [3.1, 2.8, 3.5, 3.5, 2.0, 3.8, 4.5, None]
}

df = pd.DataFrame(data)
print("Dữ liệu ban đầu:")
print(df)
print("Kích thước:", df.shape)

# Kiểm tra dữ liệu thiếu
print("Dữ liệu thiếu:")
print(df.isnull().sum())
# Xóa trùng lặp
df = df.drop_duplicates(subset="MaSV")
# Chuẩn hóa giới tính
df["GioiTinh"] = df["GioiTinh"].replace({
    "nu": "Nữ",
    "Nữ": "Nữ",
    "Nam": "Nam"
})
df["GioiTinh"] = df["GioiTinh"].fillna("Không rõ")

# Xử lý giá trị thiếu
df["Tuoi"] = df["Tuoi"].fillna(df["Tuoi"].mean())
df["GioTuHoc"] = df["GioTuHoc"].fillna(df["GioTuHoc"].mean())
df["GioMangXaHoi"] = df["GioMangXaHoi"].fillna(df["GioMangXaHoi"].mean())
df["DiemTB"] = df["DiemTB"].fillna(df["DiemTB"].mean())

# Xử lý ngoại lệ
df.loc[df["Tuoi"] > 30, "Tuoi"] = df["Tuoi"].mean()
df.loc[df["GioTuHoc"] < 0, "GioTuHoc"] = df["GioTuHoc"].mean()
df.loc[df["GioMangXaHoi"] > 12, "GioMangXaHoi"] = df["GioMangXaHoi"].mean()
df.loc[df["DiemTB"] > 4.0, "DiemTB"] = df["DiemTB"].mean()

# In dữ liệu sau làm sạch
print("Dữ liệu sau làm sạch:")
print(df)

# Chuẩn hóa Min-Max
cols = ["Tuoi", "GioTuHoc", "GioMangXaHoi", "DiemTB"]

df_minmax = df.copy()
for col in cols:
    df_minmax[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())

print("Dữ liệu Min-Max:")
print(df_minmax)

# Chuẩn hóa Z-score
df_zscore = df.copy()
for col in cols:
    df_zscore[col] = (df[col] - df[col].mean()) / df[col].std()

print("Dữ liệu Z-score:")
print(df_zscore)

# Lưu file CSV
df.to_csv("du_lieu_sach.csv", index=False, encoding="utf-8-sig")
df_minmax.to_csv("du_lieu_minmax.csv", index=False, encoding="utf-8-sig")
df_zscore.to_csv("du_lieu_zscore.csv", index=False, encoding="utf-8-sig")

print("Đã lưu 3 file CSV")