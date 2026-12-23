
import pandas as pd
import os

file_path = "data/coffee_sales.xlsx"

# Check dataset
if not os.path.exists(file_path):
    print("Dataset not found!")
    exit()

# Load dataset
df = pd.read_excel(file_path)

print("\n========== DATASET INFORMATION ==========")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Transaction IDs:")
print(df["transaction_id"].duplicated().sum())

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\n========== INSPECTION COMPLETED ==========")
