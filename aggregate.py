import pandas as pd

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.head())

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month_name()

print(df["month"])

