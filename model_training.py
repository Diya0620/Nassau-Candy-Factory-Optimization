
import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Load processed dataset
file_path = BASE_DIR / "outputs" / "processed_data.csv"
df = pd.read_csv(file_path)

print("\n--- MODEL TRAINING ---")
print("Dataset Shape:", df.shape)

# Select input features
features = [
    "Units",
    "Order Year",
    "Order Month",
    "Order Day",
    "Division",
    "Region",
    "Ship Mode",
    "Product Name",
    "Current Factory"
]

# Select target column
X = df[features]
y = df["Sales"]

# Convert categorical columns into numerical columns
X = pd.get_dummies(X, drop_first=True)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# Create Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
r2 = r2_score(y_test, y_pred)

print("\n--- MODEL PERFORMANCE ---")
print("Mean Absolute Error (MAE):", round(mae, 2))
print("Root Mean Squared Error (RMSE):", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Save model and feature column names
model_folder = BASE_DIR / "models"
model_folder.mkdir(exist_ok=True)

model_data = {
    "model": model,
    "columns": X.columns.tolist()
}

model_path = model_folder / "sales_prediction_model.pkl"
joblib.dump(model_data, model_path)

print("\nModel saved successfully!")
print("Model Location:", model_path)

print("\nSales prediction model training completed!")
