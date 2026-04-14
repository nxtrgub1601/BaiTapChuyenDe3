import pandas as pd

df = pd.read_csv("students_performance.csv")

df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
df["Score"] = df["Score"].fillna(df["Score"].mean())

df["City"] = df["City"].str.strip().str.upper()
df["Name"] = df["Name"].str.strip().str.title()
df["Class"] = df["Class"].str.strip().str.upper()

df.to_csv("students_cleaned_final.csv", index=False)

print("Đã lưu file thành công!")