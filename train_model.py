import pandas as pd
import sqlite3

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# اتصال به دیتابیس و خواندن دیتا
conn = sqlite3.connect("countries.db")
df = pd.read_sql("SELECT * FROM countries", conn)
conn.close()

# ویژگی و هدف
X = df[["population"]]
y = df["area"]

# تقسیم داده
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# مدل
model = LinearRegression()
model.fit(X_train, y_train)

# پیش‌بینی
predictions = model.predict(X_test)

# ارزیابی
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("MAE:", mae)
print("R2 Score:", r2)

# تست یک مقدار جدید
sample = [[80000000]]
print("Predicted area:", model.predict(sample)[0])