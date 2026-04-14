import pandas as pd

df = pd.read_csv("students_performance.csv")

df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
df["Score"] = df["Score"].fillna(df["Score"].mean())

df["City"] = df["City"].str.strip().str.upper()

print("DataFrame sau khi xu ly")
print(df)

print("\nMean Score theo City")
print(df.groupby("City")["Score"].mean())

print("\nSo luong theo City")
print(df.groupby("City")["ID"].count())