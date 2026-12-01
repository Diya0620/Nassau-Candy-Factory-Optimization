
import pandas as pd
from pathlib import Path

# Load dataset
BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "Nassau Candy Distributor.csv"

df = pd.read_csv(file_path)

# Basic dataset information
print("\n--- DATASET OVERVIEW ---")
print("Dataset Shape:", df.shape)

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- COLUMN INFORMATION ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%d-%m-%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%d-%m-%Y"
)

# Calculate shipping lead time
df["Shipping Lead Time"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print("\n--- SHIPPING LEAD TIME SUMMARY ---")
print(df["Shipping Lead Time"].describe())

print("\n--- DATE RANGE ---")
print("Order Date Range:",
      df["Order Date"].min(), "to", df["Order Date"].max())

print("Ship Date Range:",
      df["Ship Date"].min(), "to", df["Ship Date"].max())

print("\nDataset inspection completed!")
