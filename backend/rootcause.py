import ee


def analyze_root_causes(
    ndvi,
    ndbi,
    ndwi,
    boundary,
    lst_value,
    uhi_value,
    heat_score
):

    # -----------------------------
    # Mean NDVI
    # -----------------------------
    ndvi_stats = ndvi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=boundary,
        scale=30,
        maxPixels=1e13
    ).getInfo()

    ndvi_value = list(ndvi_stats.values())[0]


    # -----------------------------
    # Mean NDBI
    # -----------------------------
    ndbi_stats = ndbi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=boundary,
        scale=30,
        maxPixels=1e13
    ).getInfo()

    ndbi_value = list(ndbi_stats.values())[0]


    # -----------------------------
    # Mean NDWI
    # -----------------------------
    ndwi_stats = ndwi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=boundary,
        scale=30,
        maxPixels=1e13
    ).getInfo()

    ndwi_value = list(ndwi_stats.values())[0]


    explanations = []
    scores = {}



    # -----------------------------
    # Low Vegetation
    # -----------------------------
    if ndvi_value < 0.15:

        scores["Low Vegetation"] = 95

        explanations.append(
            "Extremely low vegetation cover causing severe urban heating."
        )

    elif ndvi_value < 0.30:

        scores["Low Vegetation"] = 80

        explanations.append(
            "Limited vegetation reduces natural cooling."
        )

    else:

        scores["Low Vegetation"] = 40

        explanations.append(
            "Vegetation cover is moderate but improvement can enhance cooling."
        )



    # -----------------------------
    # Dense Built-up Area
    # -----------------------------
    if ndbi_value > 0.40:

        scores["Dense Built-up Area"] = 95

        explanations.append(
            "Highly urbanized surfaces retain significant heat."
        )

    elif ndbi_value > 0.25:

        scores["Dense Built-up Area"] = 75

        explanations.append(
            "Moderate urban development increases surface temperature."
        )

    else:

        scores["Dense Built-up Area"] = 35



    # -----------------------------
    # Water Availability
    # -----------------------------
    if ndwi_value < -0.05:

        scores["Low Water Availability"] = 90

        explanations.append(
            "Very limited water bodies reduce evaporative cooling."
        )

    elif ndwi_value < 0.10:

        scores["Low Water Availability"] = 70

        explanations.append(
            "Water availability is below ideal."
        )

    else:

        scores["Low Water Availability"] = 25



    # -----------------------------
    # Surface Temperature
    # -----------------------------
    if lst_value > 40:

        scores["Extreme Surface Temperature"] = 95

        explanations.append(
            "Land Surface Temperature is extremely high."
        )

    elif lst_value > 36:

        scores["Extreme Surface Temperature"] = 75

        explanations.append(
            "High land surface temperature detected."
        )

    else:

        scores["Extreme Surface Temperature"] = 30



    # -----------------------------
    # Urban Heat Island
    # -----------------------------
    if uhi_value > 5:

        scores["Urban Heat Island"] = 90

        explanations.append(
            "Strong Urban Heat Island effect detected."
        )

    elif uhi_value > 3:

        scores["Urban Heat Island"] = 70

        explanations.append(
            "Moderate Urban Heat Island effect."
        )

    else:

        scores["Urban Heat Island"] = 20



    # -----------------------------
    # Heat Exposure
    # -----------------------------
    if heat_score > 80:

        scores["Extreme Heat Exposure"] = 95

        explanations.append(
            "Heat score indicates severe thermal stress."
        )

    elif heat_score > 60:

        scores["Extreme Heat Exposure"] = 75

        explanations.append(
            "Heat score indicates elevated thermal stress."
        )

    else:

        scores["Extreme Heat Exposure"] = 25



    # -----------------------------
    # Sort Causes
    # -----------------------------
    ordered = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )


    primary = ordered[0][0]


    secondary = [
        item[0]
        for item in ordered[1:4]
    ]


    confidence = ordered[0][1]



    # -----------------------------
    # Percentage Distribution
    # -----------------------------
    total_score = sum(scores.values())


    root_cause_distribution = {}


    for cause, score in scores.items():

        root_cause_distribution[cause] = round(
            (score / total_score) * 100,
            1
        )



    # -----------------------------
    # Final Output
    # -----------------------------
    return {


        "Primary Cause": primary,


        "Secondary Causes": secondary,


        "Explanation": explanations,


        "Confidence": confidence,


        "Root Cause Distribution": root_cause_distribution


    }