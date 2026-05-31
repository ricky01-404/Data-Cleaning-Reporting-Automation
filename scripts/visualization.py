import pandas as pd
import matplotlib.pyplot as plt
import os

# Create visuals folder
os.makedirs("visuals", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_sales_data.csv")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"])

# -----------------------------
# 1. Sales by Region
# -----------------------------
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.savefig("visuals/sales_by_region.png")
plt.close()

# -----------------------------
# 2. Product-wise Sales
# -----------------------------
product_sales = df.groupby("Product")["Sales"].sum()

plt.figure(figsize=(8,5))
product_sales.plot(kind="bar")

plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.savefig("visuals/top_products_chart.png")
plt.close()

# -----------------------------
# 3. Monthly Sales Trend
# -----------------------------
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.savefig("visuals/monthly_sales_trend.png")
plt.close()

print("Charts generated successfully!")