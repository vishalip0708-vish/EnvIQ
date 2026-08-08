import ee
import pandas as pd

from gee import connect
from boundary import get_district_boundary
from preprocess import get_landsat_collection, get_best_image
from features import calculate_ndvi, calculate_ndbi, calculate_ndwi
from lst import calculate_lst
from uhi import calculate_uhi
from heatstress import calculate_heat_stress

print("Connecting to Google Earth Engine...")
connect()

districts = [
    "Ariyalur",
    "Chengalpattu",
    "Chennai",
    "Coimbatore",
    "Cuddalore",
    "Dharmapuri",
    "Dindigul",
    "Erode",
    "Kallakurichi",
    "Kancheepuram",
    "Karur",
    "Kanniyakumari",
    "Krishnagiri",
    "Madurai",
    "Mayiladuthurai",
    "Nagapattinam",
    "Namakkal",
    "Nilgiris",
    "Perambalur",
    "Pudukkottai",
    "Ramanathapuram",
    "Ranipet",
    "Salem",
    "Sivagangai",
    "Tenkasi",
    "Thanjavur",
    "Theni",
    "Thoothukudi",
    "Tiruchirappalli",
    "Tirunelveli",
    "Tirupathur",
    "Tiruppur",
    "Tiruvallur",
    "Tiruvannamalai",
    "Tiruvarur",
    "Vellore",
    "Viluppuram",
    "Virudhunagar"
]

all_rows = []

for district in districts:

    print("\n=================================")
    print("Processing:", district)

    try:

        boundary = get_district_boundary(district)

        collection = get_landsat_collection(boundary)

        count = collection.size().getInfo()

        print("Images:", count)

        if count == 0:
            print("Skipped")
            continue

        image = get_best_image(collection)

        lst = calculate_lst(image, boundary)
        ndvi = calculate_ndvi(image, boundary)
        ndbi = calculate_ndbi(image, boundary)
        ndwi = calculate_ndwi(image, boundary)
        uhi = calculate_uhi(lst)
        heatstress = calculate_heat_stress(lst)

        dataset = ee.Image.cat([
            lst.rename("LST"),
            ndvi.rename("NDVI"),
            ndbi.rename("NDBI"),
            ndwi.rename("NDWI"),
            uhi.rename("UHI"),
            heatstress.rename("HeatStress")
        ])

        samples = dataset.sample(
            region=boundary,
            scale=100,
            numPixels=500,
            geometries=True
        )

        features = samples.getInfo()["features"]

        print("Samples:", len(features))

        for feature in features:

            props = feature["properties"]
            coordinates = feature["geometry"]["coordinates"]

            all_rows.append({
                "District": district,
                "Latitude": coordinates[1],
                "Longitude": coordinates[0],
                "LST": props.get("LST"),
                "NDVI": props.get("NDVI"),
                "NDBI": props.get("NDBI"),
                "NDWI": props.get("NDWI"),
                "UHI": props.get("UHI"),
                "HeatStress": props.get("HeatStress")
            })

    except Exception as e:
        print(f"❌ Failed: {district}")
        print(str(e))
        continue

df = pd.DataFrame(all_rows)

df.to_csv(
    "TamilNadu_Heat_Dataset.csv",
    index=False
)

print("\n==============================")
print("Dataset Generation Completed")
print("Total Rows:", len(df))
print("Saved as TamilNadu_Heat_Dataset.csv")
print("==============================")