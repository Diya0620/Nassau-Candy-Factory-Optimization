
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load dataset
BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "Nassau Candy Distributor.csv"

df = pd.read_csv(file_path)

# Basic settings
sns.set_style("whitegrid")

# Convert date column
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%d-%m-%Y"
)

print("\n--- SALES AND PROFIT ANALYSIS ---")

print("\nTotal Sales:", df["Sales"].sum())
print("Total Gross Profit:", df["Gross Profit"].sum())
print("Total Units Sold:", df["Units"].sum())

# 1. Sales by Division
division_sales = df.groupby("Division")["Sales"].sum().sort_values(
    ascending=False
)

print("\n--- SALES BY DIVISION ---")
print(division_sales)

plt.figure(figsize=(9, 5))
division_sales.plot(kind="bar")
plt.title("Total Sales by Division")
plt.xlabel("Division")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(BASE_DIR / "charts" / "sales_by_division.png")
plt.show()

# 2. Profit by Division
division_profit = df.groupby("Division")["Gross Profit"].sum().sort_values(
    ascending=False
)

print("\n--- PROFIT BY DIVISION ---")
print(division_profit)

plt.figure(figsize=(9, 5))
division_profit.plot(kind="bar")
plt.title("Gross Profit by Division")
plt.xlabel("Division")
plt.ylabel("Gross Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(BASE_DIR / "charts" / "profit_by_division.png")
plt.show()

# 3. Sales by Region
region_sales = df.groupby("Region")["Sales"].sum().sort_values(
    ascending=False
)

print("\n--- SALES BY REGION ---")
print(region_sales)

plt.figure(figsize=(9, 5))
region_sales.plot(kind="bar")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(BASE_DIR / "charts" / "sales_by_region.png")
plt.show()

# 4. Profit by Region
region_profit = df.groupby("Region")["Gross Profit"].sum().sort_values(
    ascending=False
)

print("\n--- PROFIT BY REGION ---")
print(region_profit)

plt.figure(figsize=(9, 5))
region_profit.plot(kind="bar")
plt.title("Gross Profit by Region")
plt.xlabel("Region")
plt.ylabel("Gross Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(BASE_DIR / "charts" / "profit_by_region.png")
plt.show()

# 5. Shipping Mode Distribution
ship_mode = df["Ship Mode"].value_counts()

print("\n--- SHIPPING MODE DISTRIBUTION ---")
print(ship_mode)

plt.figure(figsize=(8, 5))
ship_mode.plot(kind="bar")
plt.title("Orders by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Number of Orders")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(BASE_DIR / "charts" / "shipping_mode.png")
plt.show()

# 6. Top 10 Products by Sales
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(
    ascending=False
).head(10)

print("\n--- TOP 10 PRODUCTS BY SALES ---")
print(top_products)

plt.figure(figsize=(11, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(BASE_DIR / "charts" / "top_products.png")
plt.show()

# 7. Monthly Sales Trend
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n--- MONTHLY SALES TREND ---")
print(monthly_sales)

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(BASE_DIR / "charts" / "monthly_sales.png")
plt.show()

print("\nEDA completed successfully!")
