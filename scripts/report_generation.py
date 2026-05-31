import pandas as pd
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_sales_data.csv")

# Total sales
total_sales = df["Sales"].sum()

# Average sales
average_sales = df["Sales"].mean()

# Region-wise sales
region_sales = df.groupby("Region")["Sales"].sum()

# Product-wise sales
product_sales = df.groupby("Product")["Sales"].sum()

# Create summary report
with open("reports/insights.txt", "w") as file:
    file.write("SALES SUMMARY REPORT\n")
    file.write("====================\n\n")

    file.write(f"Total Sales: {total_sales}\n")
    file.write(f"Average Sales: {average_sales:.2f}\n\n")

    file.write("Region-wise Sales:\n")
    file.write(str(region_sales))
    file.write("\n\n")

    file.write("Product-wise Sales:\n")
    file.write(str(product_sales))

print("Report generated successfully!")