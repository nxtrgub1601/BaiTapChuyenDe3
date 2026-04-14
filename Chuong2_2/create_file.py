import pandas as pd

# Tạo dữ liệu
data = {
    "ID": [1,2,3,4,5,6,7,8,9,10,11,12],
    "Name": ["  an","Binh ","Chi","An","Dung","Em","Fuong","giang ","Hoa","An","lan","Minh"],
    "Age": [20,21,22,20,None,19,21,20,22,20,21,22],
    "Score": [8.5,9.0,None,8.5,7.0,6.5,9.5,None,10.0,8.5,5.5,7.0],
    "City": ["hcm","HN","hcm","HCM","hn",None,"HCM","HN","hcm","HCM","hcm","HN"],
    "Bonus": [0.5,1.0,0.0,0.5,0.5,0.0,1.5,0.5,1.0,0.5,0.0,0.5],
    "Class": ["KTPM1","KTPM1","KTPM2","KTPM1","KTPM2","KTPM1","KTPM3","KTPM2","KTPM3","KTPM1","KTPM2","KTPM3"]
}

# Tạo DataFrame
df = pd.DataFrame(data)

# Ghi ra file CSV
df.to_csv("students_performance.csv", index=False)

print("✅ Đã tạo file students_performance.csv thành công!")