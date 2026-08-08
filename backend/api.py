import ee

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


# -----------------------------
# GEE
# -----------------------------

from gee import connect
from boundary import get_district_boundary
from preprocess import get_landsat_collection, get_best_image


# -----------------------------
# Analysis Modules
# -----------------------------

from lst import calculate_lst
from uhi import calculate_uhi
from heatstress import calculate_heat_stress
from hotspot import detect_hotspots
from priority import calculate_priority


from vulnerability import (
    calculate_vulnerability,
    calculate_vulnerability_statistics,
    analyze_vulnerability
)


from rootcause import analyze_root_causes
from affected_population import analyze_affected_population
from cooling_recommendation import generate_cooling_recommendation
from top5 import get_top5_hotspots
from thermal_equality import calculate_thermal_equality
from prediction import predict_heat_score


# -----------------------------
# Recommendation Engine
# -----------------------------

from recommendation_engine import recommend_strategy


# -----------------------------
# Input Parser
# -----------------------------

from input_parser import (
    extract_budget,
    extract_timeline,
    extract_area_type,
    extract_area_name,
)


# -----------------------------
# Feature Layers
# -----------------------------

from features import (
    calculate_ndvi,
    calculate_ndbi,
    calculate_ndwi,
)

from ai_chatbot import (
    get_questions,
    generate_chatbot_recommendation,
)


from utils import get_map_url



# ====================================================
# FastAPI App
# ====================================================

app = FastAPI(
    title="EnvIQ API",
    version="1.0.0"
)



# ====================================================
# CORS
# ====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# ====================================================
# Request Model
# ====================================================

class ChatRequest(BaseModel):

    action: str

    userType: str

    answers: dict = {}

    analysis: dict = {}

    rootCause: dict = {}

    affectedPopulation: dict = {}

    coolingRecommendation: dict = {}



# ====================================================
# Home API
# ====================================================

@app.get("/")
def home():

    return {
        "message": "Welcome to EnvIQ API"
    }
# ====================================================
# Analyze API
# ====================================================

@app.get("/analyze")
def analyze(district: str):


    # ----------------------------
    # Connect to Google Earth Engine
    # ----------------------------

    print("Connecting to Google Earth Engine...")

    connect()



    # ----------------------------
    # Get District Boundary
    # ----------------------------

    print("Getting district boundary...")

    boundary = get_district_boundary(district)


    print(f"Selected District: {district}")
    print("Boundary Loaded Successfully")



    # ----------------------------
    # Get Landsat Collection
    # ----------------------------

    print("Getting Landsat Collection...")

    collection = get_landsat_collection(boundary)


    image_count = collection.size().getInfo()


    print("Number of Images:", image_count)



    if image_count == 0:

        return {

            "district": district,

            "status": "Failed",

            "error": f"No Landsat images found for {district}"

        }



    # ----------------------------
    # Best Image
    # ----------------------------

    print("Selecting Best Image...")


    image = get_best_image(collection)


    print(
        "Bands:",
        image.bandNames().getInfo()
    )



    # ----------------------------
    # Feature Layers
    # ----------------------------


    print("Calculating NDVI...")

    ndvi = calculate_ndvi(
        image,
        boundary
    )



    print("Calculating NDBI...")

    ndbi = calculate_ndbi(
        image,
        boundary
    )



    print("Calculating NDWI...")

    ndwi = calculate_ndwi(
        image,
        boundary
    )



    # ----------------------------
    # Land Surface Temperature
    # ----------------------------


    print("Calculating LST...")


    lst = calculate_lst(
        image,
        boundary
    )



    lst_stats = lst.reduceRegion(

        reducer=ee.Reducer.minMax().combine(

            reducer2=ee.Reducer.mean(),

            sharedInputs=True

        ),

        geometry=boundary,

        scale=30,

        maxPixels=1e13

    ).getInfo()



    print(
        "LST Statistics:",
        lst_stats
    )
        # ----------------------------
    # UHI
    # ----------------------------

    print("Calculating UHI...")

    uhi = calculate_uhi(lst)



    # ----------------------------
    # Heat Stress
    # ----------------------------

    print("Calculating Heat Stress...")

    heatstress = calculate_heat_stress(lst)



    # ----------------------------
    # Hotspots
    # ----------------------------

    print("Detecting Hotspots...")

    hotspots = detect_hotspots(uhi)



    # ----------------------------
    # Priority
    # ----------------------------

    print("Calculating Priority...")

    priority = calculate_priority(uhi)



    # ----------------------------
    # Vulnerability
    # ----------------------------

    print("Calculating Vulnerability...")


    vulnerability = calculate_vulnerability(

        uhi,

        heatstress,

        ndvi,

        ndwi

    )



    vulnerability_stats = calculate_vulnerability_statistics(

        vulnerability,

        boundary

    )


    print(
        "Vulnerability Statistics:",
        vulnerability_stats
    )



    # ----------------------------
    # Thermal Equality
    # ----------------------------

    print("Calculating Thermal Equality...")


    thermal_equality = calculate_thermal_equality(

        lst,

        boundary

    )


    print(
        "Thermal Equality:",
        thermal_equality
    )



    # ----------------------------
    # ML Heat Score Prediction
    # ----------------------------

    print("Predicting Heat Score...")



    ndvi_value = ndvi.reduceRegion(

        reducer=ee.Reducer.mean(),

        geometry=boundary,

        scale=30,

        maxPixels=1e13

    ).get("NDVI").getInfo()



    ndbi_value = ndbi.reduceRegion(

        reducer=ee.Reducer.mean(),

        geometry=boundary,

        scale=30,

        maxPixels=1e13

    ).get("NDBI").getInfo()



    ndwi_value = ndwi.reduceRegion(

        reducer=ee.Reducer.mean(),

        geometry=boundary,

        scale=30,

        maxPixels=1e13

    ).get("NDWI").getInfo()



    uhi_value = uhi.reduceRegion(

        reducer=ee.Reducer.mean(),

        geometry=boundary,

        scale=30,

        maxPixels=1e13

    ).get("UHI").getInfo()



    heatstress_value = heatstress.reduceRegion(

        reducer=ee.Reducer.mean(),

        geometry=boundary,

        scale=30,

        maxPixels=1e13

    ).get("HeatStress").getInfo()



    # ----------------------------
    # Get Mean LST Value Safely
    # ----------------------------

    lst_value = None


    if "ST_B10_mean" in lst_stats:

        lst_value = lst_stats["ST_B10_mean"]


    elif "LST_mean" in lst_stats:

        lst_value = lst_stats["LST_mean"]


    else:

        for key, value in lst_stats.items():

            if key.endswith("_mean"):

                lst_value = value

                break



    heat_score = predict_heat_score(

        lst=lst_value,

        ndvi=ndvi_value,

        ndbi=ndbi_value,

        ndwi=ndwi_value,

        uhi=uhi_value,

        heatstress=heatstress_value

    )


    print(
        "Predicted Heat Score:",
        round(heat_score, 2)
    )
     



    # ----------------------------
    # Root Cause Analysis
    # ----------------------------

    print("Analyzing Root Causes...")


    root_cause = analyze_root_causes(
    ndvi,
    ndbi,
    ndwi,
    boundary,
    lst_value,
    uhi_value,
    heat_score
)


    print(
        "Root Cause Analysis:",
        root_cause
    )
   # ----------------------------
    # Affected Population
    # ----------------------------

    print("Analyzing Affected Population...")


    affected_population = analyze_affected_population(
    heat_score,
    lst_value,
    uhi_value,
    ndvi_value,
    root_cause
)

    vulnerability_assessment = analyze_vulnerability(
    heat_score,
    lst_value,
    uhi_value,
    ndvi_value,
    root_cause
)

    print(
        "Affected Population:",
        affected_population
    )


    # ----------------------------
    # Cooling Recommendation
    # ----------------------------

    print("Generating Cooling Recommendations...")


    cooling_recommendation = generate_cooling_recommendation(
    heat_score,
    lst_value,
    uhi_value,
    ndvi_value,
    ndbi_value,
    ndwi_value,
    root_cause
)

    print(
        "Cooling Recommendation:",
        cooling_recommendation
    )



    # ----------------------------
    # Top 5 Hotspots
    # ----------------------------

    print("Finding Top 5 Hotspots...")


    top5 = get_top5_hotspots(

        lst,

        boundary

    )


    print(
        "Top 5 Hotspots:",
        top5
    )



    # ----------------------------
    # Visualization Settings
    # ----------------------------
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

        "palette": [

            "blue",

            "white",

            "red"

        ]

    }



    heat_vis = {

        "min": 0,

        "max": 1,

        "palette": [

            "yellow",

            "red"

        ]

    }



    hotspot_vis = {

        "min": 0,

        "max": 1,

        "palette": [

            "white",

            "red"

        ]

    }



    # ----------------------------
    # Generate Map URLs
    # ----------------------------

    print("Generating LST URL...")

    lst_url = get_map_url(

        lst,

        lst_vis

    )



    print("Generating UHI URL...")


    uhi_url = get_map_url(

        uhi,

        uhi_vis

    )



    print("Generating Heat Stress URL...")


    heat_url = get_map_url(

        heatstress,

        heat_vis

    )



    print("Generating Hotspot URL...")


    hotspot_url = get_map_url(

        hotspots,

        hotspot_vis

    )


    print(
        "All map URLs generated successfully!"
    )



    # ----------------------------
    # District Centers
    # ----------------------------

    district_centers = {

        "Coimbatore": [11.0168, 76.9558],

        "Salem": [11.6643, 78.1460],

        "Chennai": [13.0827, 80.2707],

        "Madurai": [9.9252, 78.1198],

        "Erode": [11.3410, 77.7172]

    }



    # ----------------------------
    # Return Response
    # ----------------------------

    return {

        "district": district,

        "status": "Analysis Completed",

        "heatScore": round(
            heat_score,
            2
        ),


        "averageLST": round(
            lst_value,
            2
        ) if lst_value else 0,


        "maxLST": round(
            lst_stats.get(
                "ST_B10_max",
                0
            ),
            2
        ),


        "ndvi": round(
            ndvi_value,
            3
        ),


        "uhi": round(
            uhi_value,
            2
        ),



        "center": district_centers.get(

            district,

            [11.0168, 76.9558]

        ),



        "top5": top5,


        "rootCause": root_cause,


        "affectedPopulation": affected_population,

        "vulnerabilityAssessment": vulnerability_assessment,


        "coolingRecommendation": cooling_recommendation,


        "thermalEquality": thermal_equality,



        "statistics": {

            "lst": lst_stats,

            "vulnerability": vulnerability_stats

        },



        "maps": {

            "LST": lst_url,

            "UHI": uhi_url,

            "Heat Stress": heat_url,

            "Hotspots": hotspot_url

        }

    }
## ====================================================
# Chat API
# ====================================================

# ==========================================================
# EnvIQ AI Chatbot API
# ==========================================================

@app.post("/chat")
def chat(request: ChatRequest):

    action = request.action
    user_type = request.userType

    # ------------------------------------------------------
    # STEP 1
    # Return Questions
    # ------------------------------------------------------

    if action == "questions":

        questions = get_questions(user_type)

        return {
            "success": True,
            "questions": questions
        }

    # ------------------------------------------------------
    # STEP 2
    # Generate Recommendation
    # ------------------------------------------------------

    elif action == "recommend":

        result = generate_chatbot_recommendation(

            user_type=user_type,

            answers=request.answers,

            analysis=request.analysis,

            root_cause=request.rootCause,

            affected_population=request.affectedPopulation,

            cooling_recommendation=request.coolingRecommendation

        )

        return {

            "success": True,

            "result": result

        }

    # ------------------------------------------------------
    # Invalid Action
    # ------------------------------------------------------

    return {

        "success": False,

        "message": "Invalid action."

    }