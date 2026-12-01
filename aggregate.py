# Reflections: 1. Yes, someone unfamiliar with the dataset could quickly grasp the main takeaway from each chart
# because every plot uses clear titles, descriptive axis labels, and distinct visual structures
# (sorted bars for regional/category rankings, connected markers for monthly trends, and bins for
# order distribution). To make them even faster to scan, I could add direct data value labels on
# top of the bars or a dashed vertical line marking the median on the histogram.

# 2. Q1 (Region): "[Top Region] drove $[Top Revenue] in total revenue, which is [Z]% above the regional average."
# Q2 (Monthly Trend): "Month [Peak Month] generated $[Peak Revenue] in revenue, which is [Z]% above the monthly average."
# Q3 (Order Distribution): "The median order size is $[Median], compared to a mean of $[Mean], confirming a right-skewed distribution pulled upward by large outlier orders."

# 3. The trickiest part of this workflow was keeping track of aggregated DataFrames versus the raw DataFrame
# (making sure to group and sum before plotting) and remembering to parse dates and create the charts/
# folder before saving PNGs. Practicing this pipeline now makes the structure for the Module 16 capstone clear.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# EXERCISE 1:

by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)
print(by_region)

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

top_region = by_region.iloc[0]["region"]
top_rev = by_region.iloc[0]["revenue"]
print(f"The top region is {top_region} with ${top_rev:,.2f} in total revenue.")

# EXERCISE 2:

df["month"] = df["order_date"].dt.month
monthly_rev = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0).reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly_rev["month"], monthly_rev["revenue"], marker="o", color="#fbbf24")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
pct_above = ((peak_row["revenue"] - monthly_rev["revenue"].mean()) / monthly_rev["revenue"].mean()) * 100
print(f"The peak month is Month {int(peak_row['month'])}, which is {pct_above:.1f}% above the monthly average.")

# EXERCISE 3:

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="#fbbf24", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

median_rev = df["revenue"].median()
mean_rev = df["revenue"].mean()
print(f"Median order size: ${median_rev:,.2f} | Mean order size: ${mean_rev:,.2f}")
skew_type = "right-skewed" if mean_rev > median_rev else ("left-skewed" if mean_rev < median_rev else "approximately symmetric")
print(f"The distribution is {skew_type}, so median is a better measure of a typical order because outliers pull the mean.")

# EXERCISE 4:

rev_by_category = (
    df.groupby("category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=True)
)

plt.figure(figsize=(10, 5))
plt.barh(rev_by_category["category"], rev_by_category["revenue"], color="#fbbf24")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()

# EXERCISE 5:

plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#fbbf24")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

# EXERCISE 6:

by_region_agg = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region_agg["aov"] = by_region_agg["revenue"] / by_region_agg["order_id"]
print(by_region_agg.sort_values("aov", ascending=False))

# EXERCISE 7:

sections = [
    ("## Q1: Revenue by Region", "Which region generates the highest total sales revenue?"),
    ("## Q2: Monthly Revenue Trend", "How does total revenue fluctuate across the 12 months of the year?"),
    ("## Q3: Order Size Distribution", "What is the distribution of individual order sizes, and how do typical orders compare to outliers?"),
    ("## Q4: Revenue by Product Category", "Which product categories drive the largest share of overall revenue?")
]
for heading, question in sections:
    print(f"{heading}\n{question}\n")