import pandas as pd

# Load dataset
df = pd.read_csv("data/sales_data.csv")

print("Original Dataset:")
print(df.head())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Handle missing values
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

# Clean text columns
df["Customer Name"] = df["Customer Name"].astype(str).str.strip().str.title()
df["Region"] = df["Region"].astype(str).str.strip().str.title()

# Standardize date format
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")

# Save cleaned dataset
df.to_csv("data/cleaned_sales_data.csv", index=False)

print("\nData cleaning completed!")
print("Cleaned file saved successfully.")