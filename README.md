# Factory Reallocation & Shipping Optimization Recommendation System for Nassau Candy Distributor

An interactive data analysis and recommendation dashboard developed to study product sales, factory performance, product segmentation, and factory locations for Nassau Candy Distributor.

## 🚀 Live Dashboard

**Streamlit App:** https://factory-insights-2026.streamlit.app/

## 📌 Project Overview

This project focuses on analyzing the sales and gross profit performance of Nassau Candy Distributor.

It uses data analysis, machine learning, clustering, and factory location analysis to generate business insights and support hypothetical factory planning decisions.

The project also includes an interactive Streamlit dashboard to explore sales trends, factory performance, product recommendations, and factory distance comparisons.

## 🎯 Objectives

- Analyze product sales and gross profit.
- Compare the performance of different factories.
- Identify high, medium, and low sales product groups.
- Build a sales estimation model.
- Analyze distances between factory locations.
- Generate data-based business recommendations.
- Develop an interactive Streamlit dashboard.

## ✨ Key Features

- Interactive dashboard with Division and Factory filters.
- Key Performance Indicators (KPIs).
- Sales and profit analysis by division and region.
- Factory performance comparison.
- Product segmentation using K-Means clustering.
- Sales estimation using Random Forest Regression.
- Product and factory recommendations.
- Straight-line distance comparison between factories.

## 📊 Dataset Description

The project uses the Nassau Candy Distributor dataset.

- Total Records: 10,194
- Total Columns: 18
- Missing Values: 0
- Duplicate Records: 0
- Products: 15
- Factories: 5

The dataset contains information about orders, products, sales, units, gross profit, cost, shipping mode, division, region, and other business details.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Streamlit

## ⚙️ Project Methodology

### 1. Data Cleaning
- Loaded and inspected the dataset.
- Checked missing values and duplicate records.
- Converted date columns into proper date formats.
- Prepared the dataset for further analysis.

### 2. Exploratory Data Analysis (EDA)
- Analyzed sales and gross profit by division.
- Compared regional sales performance.
- Studied shipping modes.
- Identified top-selling products.

### 3. Feature Engineering
- Created order year, month, and day features.
- Calculated sales per unit and profit per unit.
- Calculated profit margin.
- Mapped products to their respective factories.

### 4. Model Training
- Used Random Forest Regression for sales estimation.
- Evaluated the model using MAE, RMSE, and R² score.

### 5. Product Segmentation
- Applied K-Means clustering.
- Grouped products into High Sales, Medium Sales, and Low Sales categories based on cluster analysis.

### 6. Factory Analysis
- Compared factory sales and gross profit.
- Calculated straight-line distances between factory locations using the Haversine formula.

### 7. Recommendation System
- Generated product priority recommendations using sales-based thresholds.
- Created factory performance summaries.

## 📈 Key Project Results

### Overall Business Performance

| Metric | Value |
|---|---:|
| Total Sales | $141,783.63 |
| Gross Profit | $93,442.80 |
| Units Sold | 38,654 |
| Products | 15 |
| Factories | 5 |

### Factory Performance

| Factory | Sales | Gross Profit |
|---|---:|---:|
| Lot's O' Nuts | $76,340.15 | $52,771.05 |
| Wicked Choccy's | $55,352.75 | $36,053.57 |
| Secret Factory | $8,587.50 | $4,344.70 |
| The Other Factory | $1,282.25 | $152.25 |
| Sugar Shack | $220.98 | $121.23 |

### Machine Learning Results

Random Forest Regression model evaluation:

- MAE: 0.02
- RMSE: 0.39
- R² Score: 0.9985

K-Means clustering silhouette score: 0.6389

## 📁 Project Structure

```text
Nassau_Candy_Optimization/
│
├── data/
├── notebooks/
├── models/
├── outputs/
├── charts/
│
├── data_cleaning.py
├── eda.py
├── feature_engineering.py
├── model_training.py
├── clustering.py
├── optimization.py
├── recommendation.py
├── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Diya0620/Nassau-Candy-Factory-Optimization.git
```

### Step 2: Open the Project Folder

```bash
cd Nassau-Candy-Factory-Optimization
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
py -m streamlit run app.py
```

The dashboard will open in your browser.

## ⚠️ Limitations

- The dataset does not contain actual customer delivery coordinates.
- Actual shipping costs and factory capacity information are not available.
- Factory distances represent straight-line distances, not actual road routes.
- The available date fields produce unusually large calculated shipping intervals, so shipping lead-time prediction is not treated as a validated result.
- Alternative factory assignments and their actual outcomes are not available.
- Recommendations are based on historical sales thresholds and should be treated as planning suggestions, not proven factory reallocation decisions.
- The high model R² score should not be interpreted as proof of general forecasting accuracy.

Therefore, this project provides business analysis and hypothetical planning support rather than verified shipping-time or cost savings.

## 🏁 Conclusion

This project demonstrates how data analysis, machine learning, clustering, and visualization can be used to understand business performance.

The interactive dashboard helps explore product sales, factory performance, and product-level recommendations in a simple and organized way.

## 👩‍💻 Author

**Diya Kumari**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/Diya0620

## 🔗 Project Links

- **GitHub Repository:** https://github.com/Diya0620/Nassau-Candy-Factory-Optimization
- **Live Streamlit Dashboard:** https://factory-insights-2026.streamlit.app/
