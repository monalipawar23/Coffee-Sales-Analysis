
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/coffee_sales_features.csv")

os.makedirs("reports/charts", exist_ok=True)

# 1. Sales by Store Location
store_sales = df.groupby("store_location")["revenue"].sum()

plt.figure(figsize=(9, 5))
store_sales.plot(kind="bar")
plt.title("Revenue by Store Location")
plt.xlabel("Store Location")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("reports/charts/store_sales.png")
plt.close()

# 2. Sales by Time Period
time_sales = df.groupby("time_period")["revenue"].sum()

plt.figure(figsize=(8, 5))
time_sales.plot(kind="bar")
plt.title("Revenue by Time Period")
plt.xlabel("Time Period")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("reports/charts/time_period_sales.png")
plt.close()

# 3. Top 10 Product Categories
product_sales = (
    df.groupby("product_category")["transaction_qty"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
product_sales.plot(kind="bar", color="brown")
plt.title("Top 10 Product Categories")
plt.xlabel("Product Category")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("reports/charts/top_products.png")
plt.close()

print("All charts created successfully!")
print("Check the reports/charts folder.")
