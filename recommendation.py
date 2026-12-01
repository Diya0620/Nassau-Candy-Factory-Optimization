
import pandas as pd
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent

# Load processed data
file_path = BASE_DIR / "outputs" / "processed_data.csv"
df = pd.read_csv(file_path)

# Product-wise analysis
product_summary = df.groupby(
    ["Product Name", "Current Factory", "Division"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Gross_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum")
).reset_index()

# Calculate profit margin
product_summary["Profit_Margin"] = (
    product_summary["Total_Gross_Profit"] /
    product_summary["Total_Sales"] * 100
)

# Create recommendation column
def make_recommendation(row):

    if row["Total_Sales"] >= 20000:
        return "High Priority - Monitor current factory performance"

    elif row["Total_Sales"] >= 5000:
        return "Medium Priority - Review factory allocation"

    else:
        return "Low Priority - Review demand before reassignment"


product_summary["Recommendation"] = product_summary.apply(
    make_recommendation, axis=1
)

# Sort products by sales
product_summary = product_summary.sort_values(
    by="Total_Sales", ascending=False
)

# Save product recommendations
output_path = BASE_DIR / "outputs" / "product_recommendations.csv"
product_summary.to_csv(output_path, index=False)

# Factory-wise recommendation summary
factory_summary = df.groupby("Current Factory").agg(
    Total_Sales=("Sales", "sum"),
    Total_Gross_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum")
).reset_index()

factory_summary["Profit_Margin"] = (
    factory_summary["Total_Gross_Profit"] /
    factory_summary["Total_Sales"] * 100
)

factory_summary = factory_summary.sort_values(
    by="Total_Sales", ascending=False
)

factory_output = BASE_DIR / "outputs" / "factory_recommendations.csv"
factory_summary.to_csv(factory_output, index=False)

# Display results
print("\nPRODUCT RECOMMENDATIONS")
print(product_summary.to_string(index=False))

print("\nFACTORY PERFORMANCE")
print(factory_summary.to_string(index=False))

print("\nRecommendation files saved successfully!")
print("1. outputs/product_recommendations.csv")
print("2. outputs/factory_recommendations.csv")

print("\nNote: Recommendations are based on historical sales.")
print("They do not guarantee shipping-time or cost improvements.")
