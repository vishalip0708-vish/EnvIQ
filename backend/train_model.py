import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

print("Loading Dataset...")

df = pd.read_csv("TamilNadu_Heat_Dataset.csv")

# Input Features
X = df[[
    "LST",
    "NDVI",
    "NDBI",
    "NDWI",
    "UHI",
    "HeatStress"
]]

# Target
y = df["HeatScore"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training ML Model...")

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

print("Training Completed!")

# Prediction
y_pred = model.predict(X_test)

print("\n========== MODEL PERFORMANCE ==========")

print("R² Score :", round(r2_score(y_test, y_pred), 4))
print("MAE      :", round(mean_absolute_error(y_test, y_pred), 4))
print("RMSE     :", round((mean_squared_error(y_test, y_pred))**0.5, 4))

print("\nFeature Importance")

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance)

# Save Model
joblib.dump(model, "heat_model.pkl")

print("\n✅ Model Saved Successfully!")
print("File : heat_model.pkl")