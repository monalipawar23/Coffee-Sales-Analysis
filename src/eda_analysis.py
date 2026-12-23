
import pandas as pd

# Load feature-engineered dataset
df = pd.read_csv("data/coffee_sales_features.csv")

print("========== EXPLORATORY DATA ANALYSIS ==========")

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Total Transactions:")
print(df["transaction_id"].nunique())

print("\n3. Total Quantity Sold:")
print(df["transaction_qty"].sum())

print("\n4. Total Revenue:")
print(round(df["revenue"].sum(), 2))

print("\n5. Average Transaction Revenue:")
print(round(df["revenue"].mean(), 2))

print("\n6. Sales by Store Location:")
print(df.groupby("store_location")["revenue"].sum().sort_values(ascending=False))

print("\n7. Sales by Time Period:")
print(df.groupby("time_period")["revenue"].sum().sort_values(ascending=False))

print("\n8. Top 10 Products:")
print(df.groupby("product_category")["transaction_qty"].sum().sort_values(ascending=False).head(10))

print("\n========== EDA COMPLETED ==========")
