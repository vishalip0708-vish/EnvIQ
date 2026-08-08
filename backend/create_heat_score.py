import pandas as pd
from sklearn.preprocessing import MinMaxScaler

print("Loading dataset...")

df = pd.read_csv("TamilNadu_Heat_Dataset.csv")

# Features to normalize
features = ["LST", "UHI", "NDVI", "NDBI", "NDWI"]

scaler = MinMaxScaler()

df[features] = scaler.fit_transform(df[features])

# Higher NDVI and NDWI reduce heat risk
ndvi_risk = 1 - df["NDVI"]
ndwi_risk = 1 - df["NDWI"]

# Heat Risk Score (0–100)
df["HeatScore"] = (
    0.40 * df["LST"] +
    0.30 * df["UHI"] +
    0.15 * ndvi_risk +
    0.10 * df["NDBI"] +
    0.05 * ndwi_risk
) * 100

df["HeatScore"] = df["HeatScore"].round(2)

df.to_csv("TamilNadu_Heat_Dataset.csv", index=False)

print("✅ HeatScore created successfully!")

print(df[["LST", "UHI", "NDVI", "NDBI", "NDWI", "HeatScore"]].head())