
# ISM2411 Lab 15
# Name: Larissa Paiva

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the sales data
df = pd.read_csv("data/clean_sales.csv")

# Convert order_date into a date format
df["order_date"] = pd.to_datetime(df["order_date"])

# Q1: Revenue by region

region_revenue = df.groupby("region")["revenue"].sum().reset_index()

# Sort revenue from highest to lowest
region_revenue = region_revenue.sort_values(
    by="revenue", ascending=False
)

# Create a bar chart
plt.figure(figsize=(9, 5))
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
# Seaborn creates a cleaner-looking chart with less code
# than creating and formatting the same chart manually in Matplotlib.

# Find the top region
top_region = region_revenue.iloc[0]

print("Q1:", top_region["region"],
      "had the highest revenue of $",
      round(top_region["revenue"], 2))

# Q2: Monthly revenue trend

# Extract the month from each order date
df["month"] = df["order_date"].dt.month

# Calculate total revenue for each month
monthly_revenue = df.groupby("month")["revenue"].sum()

# Make sure all 12 months appear
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

# Calculate the average and peak month
average_revenue = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

# Create a line chart
plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print("Q2: Month", peak_month, "had the highest revenue.")
print("It was", round(percentage_above_average, 2),
      "% above the average monthly revenue.")

# Q3: Order size distribution

# Calculate the mean and median
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("Q3: Mean order size: $", round(mean_order, 2))
print("Q3: Median order size: $", round(median_order, 2))

# Create a histogram
plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, color="cornflowerblue", edgecolor="black")

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# Determine the distribution
if mean_order > median_order:
    print("The distribution is right-skewed.")
    print("The median may better represent a typical order.")
elif mean_order < median_order:
    print("The distribution is left-skewed.")
    print("The median may better represent a typical order.")
else:
    print("The distribution is approximately symmetric.")

# Q4: Which product category generates the most revenue?

# Calculate revenue for each product category
category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()

category_revenue = category_revenue.sort_values(
    by="revenue", ascending=False
)

# A bar chart is appropriate because it makes comparing
# revenue across different product categories easy.

plt.figure(figsize=(10, 5))
plt.bar(category_revenue["product_category"],
        category_revenue["revenue"],
        color="mediumseagreen")

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print("Q4: The highest revenue came from:",
      category_revenue.iloc[0]["product_category"])

# Q6: Multiple aggregations

# Calculate total revenue and order count by region
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

# Calculate average order value
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nQ6: Revenue and Order Count by Region")
print(region_summary)

# Find the region with the most orders
most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]

# Find the region with the highest average order value
highest_average = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print("\nRegion with the most orders:", most_orders["region"])
print("Region with the highest average order value:",
      highest_average["region"])

# The region with the most orders is not necessarily
# the region with the highest average order value.


# ==========================================
# SELF-ASSESSMENT / REFLECTION
# ==========================================

# 1. My four charts make the information easier to
# understand because they each have a clear title and
# labels. The bar charts make it easy to compare regions
# and product categories, while the line chart shows
# how revenue changes throughout the year. The histogram
# shows how order amounts are distributed.

# 2. My findings include:
#
# Q1: The South region had the highest total revenue
# at $605,454.95, which was above
# the average regional revenue.

# Q2: December had the highest monthly revenue,
# which was 26.48% above the average monthly revenue.
#
# Q3: The mean order size was $409.32, while the
# median was $144.99. The distribution was right-skewed,
# meaning a few larger orders increased the average.
# The median is a better representation of a typical order.
#
# Q4: Electronics generated the most revenue among
# the product categories.
#
# Q6: The South region had the most orders, while
# the North region had the highest average order value.

# 3. The most difficult part of this lab was setting up
# the folders and making sure the files were in the
# right places. Making the charts
# also took some practice. I learned how to group data,
# calculate totals and averages, and use different
# charts to understand business information.
