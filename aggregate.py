# Reflection Part 1
# 1. Yes they could state the key finding because you can look at the tyitle of the graph
# or look athe x and y axis labels to get a clue.

# 2. The most difficult part of this lab was organizing
# aggregated data and selecting the appropriate chart
# for each business question. I also experienced some
# difficulties connecting my local project to GitHub.
# This assignment helped me better understand how to
# transform raw data into meaningful business insights
# using Pandas, Matplotlib, and Seaborn.


#Exercise 1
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
import seaborn as sns 

plt.figure(figsize=(10, 5))
sns.histplot(data=by_region, x="region", y="revenue",color="#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

# Exercise 5
# I replaced the histogram in Q1 with a seaborn histogram chart and visually it shows the
# same information as the original but in a more appealing way by having blocks of color to show which region generated the most revenue.

# Exercise 2
monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue.png", dpi=150)
plt.show()

peak_revenue = monthly["revenue"].max()
avg_monthly = monthly["revenue"].mean()

percent_above = ((peak_revenue - avg_monthly) / avg_monthly) * 100

print(f"December generated ${peak_revenue:,.2f}, "
      f"which was {percent_above:.2f}% above average.")
# The peak month was December and the percent above average was 25.88%

# Exercise 3
plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Order Size ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

mean = df["revenue"].mean()
median = df["revenue"].median()

print("Mean order size:", round(mean, 2))
print("Median order size:", round(median, 2))

# The graph shows a right-skewed distribution, showing that for a business analyst
# you should choose the median as a better measure than the mean.


# Exercise 6
region_summary = df.groupby("region").agg({"revenue": "sum","order_id": "count"}).reset_index()

region_summary["aov"] = (region_summary["revenue"] / region_summary["order_id"])

print(region_summary)


# Exercise 4
by_aov = region_summary.sort_values("aov", ascending=False)

# A bar chart is appropriate because it allows managers
# to compare average order values across different regions
# and identify where customers spend the most per order.

plt.figure(figsize=(10, 5))
plt.bar(by_aov["region"], by_aov["aov"], color="#a78bfa")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

# Reflection Part 2

avg_region = by_region["revenue"].mean()
top_region = by_region.iloc[0]["region"]
top_revenue = by_region.iloc[0]["revenue"]

region_percent = ((top_revenue - avg_region) / avg_region) * 100

print(f"{top_region} generated ${top_revenue:,.2f} in revenue, "f"which was {region_percent:.2f}% above the regional average.")

print(f"December generated ${peak_revenue:,.2f}, "f"which was {percent_above:.2f}% above the monthly average.")

order_percent = ((mean - median) / median) * 100

print(f"The mean order size was ${mean:,.2f}, "f"compared to a median of ${median:,.2f}. "f"The mean differed from the median by {order_percent:.2f}%.")