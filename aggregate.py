import pandas as pd

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.head())

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month_name()

print(df["month"])

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]
print(by_region.sort_values("aov", ascending=False))

by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False))

print(by_region)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()