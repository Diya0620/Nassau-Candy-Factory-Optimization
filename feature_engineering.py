
import pandas as pd
from pathlib import Path

# Load dataset
BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "Nassau Candy Distributor.csv"

df = pd.read_csv(file_path)

# Convert Order Date
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%d-%m-%Y"
)

# Extract date features
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Order Day"] = df["Order Date"].dt.day

# Calculate sales and profit features
df["Sales Per Unit"] = df["Sales"] / df["Units"]

df["Profit Per Unit"] = (
    df["Gross Profit"] / df["Units"]
)

df["Profit Margin (%)"] = (
    df["Gross Profit"] / df["Sales"]
) * 100

# Map products to their current factories
factory_mapping = {
    "Wonka Bar - Nutty Crunch Surprise": "Lot's O' Nuts",
    "Wonka Bar - Fudge Mallows": "Lot's O' Nuts",
    "Wonka Bar -Scrumdiddlyumptious": "Lot's O' Nuts",
    "Wonka Bar - Milk Chocolate": "Wicked Choccy's",
    "Wonka Bar - Triple Dazzle Caramel": "Wicked Choccy's",
    "Laffy Taffy": "Sugar Shack",
    "SweeTARTS": "Sugar Shack",
    "Nerds": "Sugar Shack",
    "Fun Dip": "Sugar Shack",
    "Fizzy Lifting Drinks": "Sugar Shack",
    "Everlasting Gobstopper": "Secret Factory",
    "Hair Toffee": "The Other Factory",
    "Lickable Wallpaper": "Secret Factory",
    "Wonka Gum": "Secret Factory",
    "Kazookles": "The Other Factory"
}

df["Current Factory"] = df["Product Name"].map(
    factory_mapping
)

# Check for products without factory mapping
print("\n--- FACTORY MAPPING CHECK ---")
print("Unmapped Products:", df["Current Factory"].isnull().sum())

# Display new features
print("\n--- NEW FEATURES ---")
print(df[[
    "Product Name",
    "Order Year",
    "Order Month",
    "Sales Per Unit",
    "Profit Per Unit",
    "Profit Margin (%)",
    "Current Factory"
]].head(10))

# Factory-wise sales
print("\n--- FACTORY-WISE SALES ---")
print(
    df.groupby("Current Factory")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# Save processed dataset
output_folder = BASE_DIR / "outputs"
output_folder.mkdir(exist_ok=True)

output_path = output_folder / "processed_data.csv"
df.to_csv(output_path, index=False)

print("\nProcessed dataset saved successfully!")
