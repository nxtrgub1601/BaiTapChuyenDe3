import pandas as pd
df = pd.read_csv("students_performance.csv")
# Name
df["Name"] = df["Name"].str.strip().str.title()
# City
df["City"] = df["City"].str.strip().str.upper()
# Class
df["Class"] = df["Class"].str.strip().str.upper()
print(df)