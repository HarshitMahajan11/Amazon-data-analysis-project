
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("amazon_sales_data.csv")

# Basic info
print("Dataset Overview:")
print(df.head())
print("\nSummary Statistics:")
print(df.describe())

# Total Revenue
total_revenue = df["total_revenue"].sum()
print(f"\nTotal Revenue: ${total_revenue:,.2f}")

# Revenue by Category
category_revenue = df.groupby("product_category")["total_revenue"].sum()
print("\nRevenue by Category:")
print(category_revenue)

# Plot revenue by category
category_revenue.plot(kind="bar")
plt.title("Revenue by Product Category")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.savefig("revenue_by_category.png")
plt.show()

# Monthly Sales Trend
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.to_period("M")
monthly_sales = df.groupby("month")["total_revenue"].sum()

monthly_sales.plot()
plt.title("Monthly Revenue Trend")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.savefig("monthly_revenue_trend.png")
plt.show()
