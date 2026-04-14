import pandas as pd
import os

file_path = "Ecommerce_Consumer_Behavior_Analysis_Data.csv"
clean_path = "cleaned_ecommerce_data.csv"

if not os.path.exists(file_path):
    print("❌ Không tìm thấy file:", file_path)
    exit()
else:
    print("✅ Đã tìm thấy file")
df = pd.read_csv(file_path)
df_clean = df.copy()
df_clean = df_clean.drop_duplicates()
for col in df_clean.columns:
    if pd.api.types.is_numeric_dtype(df_clean[col]):
        df_clean[col] = df_clean[col].fillna(df_clean[col].median())
    else:
        if not df_clean[col].mode().empty:
            df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0])
        else:
            df_clean[col] = df_clean[col].fillna("Unknown")

for col in df_clean.select_dtypes(include=['object', 'string']).columns:
    df_clean[col] = df_clean[col].astype(str).str.strip()
df_clean.to_csv(clean_path, index=False)

print("🎉 Làm sạch dữ liệu thành công!")
print("📁 File lưu tại:", clean_path)