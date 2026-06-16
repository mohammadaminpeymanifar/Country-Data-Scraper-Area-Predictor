import pandas as pd
import sqlite3

# خواندن داده از CSV
df = pd.read_csv("countries.csv")

# ساخت اتصال به دیتابیس
conn = sqlite3.connect("countries.db")

# ذخیره در جدول
df.to_sql("countries", conn, if_exists="replace", index=False)

conn.close()

print("Data saved to database successfully.")