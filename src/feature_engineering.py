
import pandas as pd
import os

print("========== ADVANCED FEATURE ENGINEERING ==========")

# Load original dataset
df = pd.read_excel("data/coffee_sales.xlsx")

print("Original Dataset:", df.shape)

# Remove duplicate transactions
df = df.drop_duplicates(subset=["transaction_id"])

# Convert transaction time
df["transaction_time"] = pd.to_datetime(
    df["transaction_time"].astype(str),
    format="%H:%M:%S",
    errors="coerce"
)

# Remove invalid records
df = df.dropna(subset=["transaction_time"])
df = df[
    (df["transaction_qty"] > 0) &
    (df["unit_price"] > 0)
].copy()

# Revenue calculation
df["revenue"] = df["transaction_qty"] * df["unit_price"]

# Extract time features
df["hour"] = df["transaction_time"].dt.hour
df["minute"] = df["transaction_time"].dt.minute

# Business time periods
def get_time_period(hour):
    if 6 <= hour <= 11:
        return "Morning"
    elif 12 <= hour <= 16:
        return "Afternoon"
    elif 17 <= hour <= 21:
        return "Evening"
    else:
        return "Late Hours"

df["time_period"] = df["hour"].apply(get_time_period)

# Additional business features
df["revenue_category"] = pd.cut(
    df["revenue"],
    bins=[0, 5, 10, 20, float("inf")],
    labels=["Low", "Medium", "High", "Premium"]
)

df["year"] = df["year"].astype(int)

# Save processed dataset
os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/coffee_sales_features.csv",
    index=False
)

print("\nCleaned Dataset Shape:", df.shape)
print("\nTotal Revenue:", round(df["revenue"].sum(), 2))
print("Total Quantity Sold:", df["transaction_qty"].sum())
print("Unique Transactions:", df["transaction_id"].nunique())

print("\nSales by Time Period:")
print(df.groupby("time_period", observed=True)["revenue"].sum())

print("\nTop 5 Product Categories:")
print(
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nNew Columns:")
print(df.columns.tolist())

print("\nFeature-engineered dataset saved successfully!")
print("File: data/coffee_sales_features.csv")

print("\n========== COMPLETED ==========")
