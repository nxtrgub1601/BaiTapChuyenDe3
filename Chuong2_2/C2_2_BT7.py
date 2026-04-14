import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students_performance.csv")

df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
df["Score"] = df["Score"].fillna(df["Score"].mean())

df["City"] = df["City"].str.strip().str.upper()

city_count = df.groupby("City")["ID"].count()

city_count.plot(kind="bar")

plt.title("So luong sinh vien theo City")
plt.xlabel("City")
plt.ylabel("So luong")

plt.show()