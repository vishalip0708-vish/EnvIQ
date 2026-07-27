import ee
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from gee import connect
from boundary import get_district_boundary
from preprocess import get_landsat_collection, get_best_image
from lst import calculate_lst
from uhi import calculate_uhi
from heatstress import calculate_heat_stress
from hotspot import detect_hotspots
from priority import calculate_priority
from top5 import get_top5_hotspots
from utils import get_map_url

app = FastAPI()

# ----------------------------
# CORS Configuration
# ----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to EnvIQ API"
    }


@app.get("/analyze")
def analyze(district: str):

    print("Connecting to Google Earth Engine...")
    connect()

    print("Getting district boundary...")
    boundary = get_district_boundary(district)

    print("Selected District:", district)
    print("Boundary Loaded Successfully")

    print("Getting Landsat collection...")
    collection = get_landsat_collection(boundary)

    image_count = collection.size().getInfo()

    print("Number of Images:", image_count)

    if image_count == 0:
        return {
            "district": district,
            "status": "Failed",
            "error": f"No Landsat images found for {district}"
        }

    print("Selecting best image...")
    image = get_best_image(collection)

    print("Bands:", image.bandNames().getInfo())

    print("Calculating LST...")
    lst = calculate_lst(image, boundary)
    stats = lst.reduceRegion(
    reducer=ee.Reducer.minMax().combine(
        reducer2=ee.Reducer.mean(),
        sharedInputs=True
    ),
    geometry=boundary,
    scale=30,
    maxPixels=1e13
)

    print("LST Statistics:", stats.getInfo())

    stats = lst.reduceRegion(
        reducer=ee.Reducer.minMax(),
        geometry=boundary,
        scale=30,
        maxPixels=1e13
    )

    print("LST Stats:", stats.getInfo())

    print("Calculating UHI...")
    uhi = calculate_uhi(lst)

    print("Calculating Heat Stress...")
    heatstress = calculate_heat_stress(lst)

    print("Detecting Hotspots...")
    hotspots = detect_hotspots(uhi)

    print("Calculating Priority...")
    priority = calculate_priority(uhi)

    print("Finding Top 5 Hotspots...")
    top5 = get_top5_hotspots(lst, boundary)

    lst_vis = {
    "min": 20,
    "max": 40,
    "palette": [
        "#0000FF",
        "#00FF00",
        "#FFA500",
        "#FF0000"
    ]
}


    uhi_vis = {
        "min": -5,
        "max": 10,
        "palette": ["blue", "white", "red"]
    }

    heat_vis = {
        "min": 1,
        "max": 1,
        "palette": ["FFFF00"]
    }

    hotspot_vis = {
        "min": 0,
        "max": 1,
        "palette": ["white", "red"]
    }

    priority_vis = {
        "min": 1,
        "max": 4,
        "palette": ["green", "yellow", "orange", "red"]
    }

    print("Generating LST URL...")
    lst_url = get_map_url(lst, lst_vis)

    print("Generating UHI URL...")
    uhi_url = get_map_url(uhi, uhi_vis)

    print("Generating Heat Stress URL...")
    heat_url = get_map_url(heatstress, heat_vis)

    print("Generating Hotspot URL...")
    hotspot_url = get_map_url(hotspots, hotspot_vis)

    print("Generating Priority URL...")
    priority_url = get_map_url(priority, priority_vis)

    print("All map URLs generated successfully!")

    district_centers = {
        "Coimbatore": [11.0168, 76.9558],
        "Salem": [11.6643, 78.1460],
        "Chennai": [13.0827, 80.2707],
        "Madurai": [9.9252, 78.1198],
        "Erode": [11.3410, 77.7172]
    }

    return {
        "district": district,
        "status": "Analysis Completed",
        "center": district_centers.get(
            district,
            [11.0168, 76.9558]
        ),
        "top5": top5,
        "maps": {
            "LST": lst_url,
            "UHI": uhi_url,
            "Heat Stress": heat_url,
            "Hotspots": hotspot_url,
            "Priority": priority_url
        }
    }