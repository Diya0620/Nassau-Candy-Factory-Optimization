
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Load processed dataset
file_path = BASE_DIR / "outputs" / "processed_data.csv"
df = pd.read_csv(file_path)

print("\n--- PRODUCT CLUSTERING ---")

# Group data product-wise
product_data = df.groupby(
    ["Product Name", "Current Factory"]
).agg({
    "Sales": ["sum", "mean"],
    "Units": "sum",
    "Gross Profit": ["sum", "mean"],
    "Cost": "mean",
    "Profit Margin (%)": "mean"
}).reset_index()

# Rename columns
product_data.columns = [
    "Product Name",
    "Current Factory",
    "Total Sales",
    "Average Sales",
    "Total Units",
    "Total Gross Profit",
    "Average Gross Profit",
    "Average Cost",
    "Average Profit Margin"
]

# Select features for clustering
features = [
    "Total Sales",
    "Average Sales",
    "Total Units",
    "Total Gross Profit",
    "Average Gross Profit",
    "Average Cost",
    "Average Profit Margin"
]

X = product_data[features]

# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply KMeans clustering
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

product_data["Cluster"] = kmeans.fit_predict(X_scaled)

# Calculate silhouette score
score = silhouette_score(X_scaled, product_data["Cluster"])

print("\nSilhouette Score:", round(score, 4))

# Give meaningful cluster names based on average sales
cluster_sales = product_data.groupby("Cluster")[
    "Total Sales"
].mean().sort_values(ascending=False)

cluster_names = {}

names = ["High Sales", "Medium Sales", "Low Sales"]

for i, cluster in enumerate(cluster_sales.index):
    cluster_names[cluster] = names[i]

product_data["Product Segment"] = product_data[
    "Cluster"
].map(cluster_names)

# Display results
print("\n--- PRODUCT CLUSTER RESULTS ---")

print(
    product_data[[
        "Product Name",
        "Current Factory",
        "Total Sales",
        "Total Units",
        "Product Segment"
    ]].sort_values("Total Sales", ascending=False)
)

# Segment summary
print("\n--- SEGMENT SUMMARY ---")

print(
    product_data.groupby("Product Segment").agg({
        "Product Name": "count",
        "Total Sales": "sum",
        "Total Units": "sum",
        "Total Gross Profit": "sum"
    })
)

# Save results
output_folder = BASE_DIR / "outputs"
output_folder.mkdir(exist_ok=True)

output_path = output_folder / "product_clusters.csv"
product_data.to_csv(output_path, index=False)

# Create clustering chart
plt.figure(figsize=(10, 6))

for segment in names:
    segment_data = product_data[
        product_data["Product Segment"] == segment
    ]

    plt.scatter(
        segment_data["Total Sales"],
        segment_data["Total Gross Profit"],
        label=segment,
        s=100
    )

plt.title("Product Clusters by Sales and Gross Profit")
plt.xlabel("Total Sales")
plt.ylabel("Total Gross Profit")
plt.legend()
plt.tight_layout()

chart_path = BASE_DIR / "charts" / "product_clusters.png"
plt.savefig(chart_path)
plt.show()

print("\nProduct clustering completed successfully!")
print("Cluster data saved:", output_path)
