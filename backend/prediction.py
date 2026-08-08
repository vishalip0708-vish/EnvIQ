import joblib
import pandas as pd

# Load the trained ML model only once
model = joblib.load("heat_model.pkl")


def predict_heat_score(lst, ndvi, ndbi, ndwi, uhi, heatstress):
    """
    Predict Heat Score using the trained ML model.
    """

    data = pd.DataFrame({
        "LST": [lst],
        "NDVI": [ndvi],
        "NDBI": [ndbi],
        "NDWI": [ndwi],
        "UHI": [uhi],
        "HeatStress": [heatstress]
    })

    prediction = model.predict(data)

    return round(float(prediction[0]), 2)