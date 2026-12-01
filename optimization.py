
import pandas as pd
import math
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent

# Load processed data
file_path = BASE_DIR / "outputs" / "processed_data.csv"
df = pd.read_csv(file_path)

# Factory locations
factories = {
    "Lot's O' Nuts": (32.881893, -111.768036),
    "Wicked Choccy's": (32.076176, -81.088371),
    "Sugar Shack": (48.11914, -96.18115),
    "Secret Factory": (41.446333, -90.565487),
    "The Other Factory": (35.1175, -89.971107)
}

# Calculate distance between two factories
def calculate_distance(lat1, lon1, lat2, lon2):

    radius = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (math.sin(dlat / 2) ** 2 +
         math.cos(lat1) * math.cos(lat2) *
         math.sin(dlon / 2) ** 2)

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return round(radius * c, 2)


# Create factory distance matrix
distance_data = []

for factory1, location1 in factories.items():

    row = {"Factory": factory1}

    for factory2, location2 in factories.items():

        distance = calculate_distance(
            location1[0], location1[1],
            location2[0], location2[1]
        )

        row[factory2] = distance

    distance_data.append(row)

distance_df = pd.DataFrame(distance_data)

# Save distance matrix
distance_path = BASE_DIR / "outputs" / "factory_distance_matrix.csv"
distance_df.to_csv(distance_path, index=False)


# Current factory performance
factory_summary = df.groupby("Current Factory").agg(
    Total_Products=("Product Name", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Gross_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum")
).reset_index()

factory_summary = factory_summary.sort_values(
    by="Total_Sales", ascending=False
)

# Save factory summary
summary_path = BASE_DIR / "outputs" / "factory_summary.csv"
factory_summary.to_csv(summary_path, index=False)


# Display results
print("\nFACTORY PERFORMANCE SUMMARY")
print(factory_summary.to_string(index=False))

print("\nFACTORY-TO-FACTORY DISTANCE MATRIX (KM)")
print(distance_df.to_string(index=False))

print("\nFiles saved successfully:")
print("1. outputs/factory_summary.csv")
print("2. outputs/factory_distance_matrix.csv")

print("\nNote: These are straight-line distances between factories.")
print("They are not actual customer delivery distances.")
