
import pandas as pd
import os

# Load dataset
file_path = "data/coffee_sales.xlsx"
df = pd.read_excel(file_path)

print("========== DATA CLEANING STARTED ==========")

# 1. Check original dataset
print("\nOriginal Dataset Shape:", df.shape)

# 2. Remove duplicate transaction records
df = df.drop_duplicates(subset=["transaction_id"])

# 3. Handle missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Remove rows with missing essential values
essential_columns = [
    "transaction_id",
    "transaction_time",
    "transaction_qty",
    "unit_price",
    "store_id",
    "store_location"
]

df = df.dropna(subset=essential_columns)

# 4. Convert data types
df["transaction_time"] = pd.to_datetime(
    df["transaction_time"].astype(str),
    format="%H:%M:%S",
    errors="coerce"
).dt.time

# 5. Remove invalid quantities and prices
df = df[
    (df["transaction_qty"] > 0) &
    (df["unit_price"] > 0)
]

# Remove invalid time records
df = df.dropna(subset=["transaction_time"])

# 6. Create revenue column
df["revenue"] = df["transaction_qty"] * df["unit_price"]

# 7. Save cleaned dataset
output_path = "data/cleaned_coffee_sales.csv"
df.to_csv(output_path, index=False)

print("\nCleaned Dataset Shape:", df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nTotal Revenue:", df["revenue"].sum())

print("\nCleaned dataset saved successfully!")
print("\n========== DATA CLEANING COMPLETED ==========")
