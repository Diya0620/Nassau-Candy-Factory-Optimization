
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent

# Page settings
st.set_page_config(
    page_title="Nassau Candy Optimization",
    page_icon="🍬",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():

    data = pd.read_csv(BASE_DIR / "outputs" / "processed_data.csv")
    products = pd.read_csv(BASE_DIR / "outputs" / "product_recommendations.csv")
    factories = pd.read_csv(BASE_DIR / "outputs" / "factory_recommendations.csv")
    clusters = pd.read_csv(BASE_DIR / "outputs" / "product_clusters.csv")
    distances = pd.read_csv(BASE_DIR / "outputs" / "factory_distance_matrix.csv")

    return data, products, factories, clusters, distances


df, products, factories, clusters, distances = load_data()

# Dashboard title
st.title("🍬 Nassau Candy Distributor")
st.subheader("Factory Reallocation & Shipping Optimization Analysis")

st.write(
    "An interactive dashboard to explore product sales, "
    "factory performance and business recommendations."
)

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

division_list = ["All"] + sorted(df["Division"].dropna().unique().tolist())

selected_division = st.sidebar.selectbox(
    "Select Division",
    division_list
)

factory_list = ["All"] + sorted(df["Current Factory"].dropna().unique().tolist())

selected_factory = st.sidebar.selectbox(
    "Select Factory",
    factory_list
)

filtered_data = df.copy()

if selected_division != "All":
    filtered_data = filtered_data[
        filtered_data["Division"] == selected_division
    ]

if selected_factory != "All":
    filtered_data = filtered_data[
        filtered_data["Current Factory"] == selected_factory
    ]

# Key performance indicators
st.header("Key Performance Indicators")

total_sales = filtered_data["Sales"].sum()
total_profit = filtered_data["Gross Profit"].sum()
total_units = filtered_data["Units"].sum()
total_products = filtered_data["Product Name"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Gross Profit", f"${total_profit:,.2f}")
col3.metric("Units Sold", f"{total_units:,}")
col4.metric("Products", total_products)

st.divider()

# Sales by division
st.header("Sales Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Sales by Division")

    division_sales = filtered_data.groupby("Division")["Sales"].sum()

    fig, ax = plt.subplots()
    division_sales.plot(kind="bar", ax=ax)
    ax.set_ylabel("Sales")
    ax.set_xlabel("Division")
    ax.tick_params(axis="x", rotation=30)

    st.pyplot(fig)
    plt.close(fig)

with col2:

    st.subheader("Profit by Division")

    division_profit = filtered_data.groupby("Division")["Gross Profit"].sum()

    fig, ax = plt.subplots()
    division_profit.plot(kind="bar", ax=ax)
    ax.set_ylabel("Gross Profit")
    ax.set_xlabel("Division")
    ax.tick_params(axis="x", rotation=30)

    st.pyplot(fig)
    plt.close(fig)

st.divider()

# Factory performance
st.header("Factory Performance")

st.dataframe(
    factories,
    use_container_width=True,
    hide_index=True
)

fig, ax = plt.subplots()

factories.plot(
    x="Current Factory",
    y="Total_Sales",
    kind="bar",
    ax=ax,
    legend=False
)

ax.set_ylabel("Total Sales")
ax.set_xlabel("Factory")
ax.tick_params(axis="x", rotation=30)

st.pyplot(fig)
plt.close(fig)

st.divider()

# Product recommendations
st.header("Product Recommendations")

st.dataframe(
    products,
    use_container_width=True,
    hide_index=True
)

st.divider()

# Product clusters
st.header("Product Segmentation")

st.dataframe(
    clusters,
    use_container_width=True,
    hide_index=True
)

st.divider()

# Factory distance matrix
st.header("Factory Distance Comparison")

st.write(
    "The following table shows straight-line distances "
    "between factories in kilometres."
)

st.dataframe(
    distances,
    use_container_width=True,
    hide_index=True
)

st.info(
    "Note: The dataset does not contain actual customer delivery "
    "coordinates or shipping costs. Therefore, this dashboard "
    "presents business analysis and hypothetical planning support, "
    "not verified shipping-time or cost savings."
)

st.success("Dashboard loaded successfully!")
