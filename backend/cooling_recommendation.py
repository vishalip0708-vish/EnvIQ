def generate_cooling_recommendation(
    heat_score,
    lst,
    uhi,
    ndvi,
    ndbi,
    ndwi,
    root_cause
):
    """
    Dynamic cooling recommendation based on
    Heat Score + LST + UHI + NDVI + NDBI + NDWI.
    """

    interventions = []

    # -----------------------
    # Priority
    # -----------------------

    if heat_score >= 80 or lst >= 40 or uhi >= 4:
        priority = "Very High"
        cooling = "4–6°C"
        timeline = "3–12 Months"

    elif heat_score >= 60 or lst >= 37 or uhi >= 3:
        priority = "High"
        cooling = "3–5°C"
        timeline = "6–18 Months"

    elif heat_score >= 40:
        priority = "Moderate"
        cooling = "2–3°C"
        timeline = "6–24 Months"

    else:
        priority = "Low"
        cooling = "1–2°C"
        timeline = "12–24 Months"

    # -----------------------
    # Vegetation
    # -----------------------

    if ndvi < 0.20:

        interventions.extend([
            "Large-scale Tree Plantation",
            "Urban Forest Development",
            "Green Corridors"
        ])

    elif ndvi < 0.35:

        interventions.extend([
            "Tree Plantation",
            "Pocket Parks"
        ])

    # -----------------------
    # Built-up
    # -----------------------

    if ndbi > 0.35:

        interventions.extend([
            "Cool Roofs",
            "Reflective Pavements",
            "Green Roofs"
        ])

    elif ndbi > 0.25:

        interventions.extend([
            "Cool Roofs",
            "Reflective Pavements"
        ])

    # -----------------------
    # Water
    # -----------------------

    if ndwi < 0.05:

        interventions.extend([
            "Rain Gardens",
            "Urban Water Bodies",
            "Rainwater Harvesting"
        ])

    elif ndwi < 0.15:

        interventions.extend([
            "Rain Gardens",
            "Permeable Pavements"
        ])

    # -----------------------
    # Severe Heat
    # -----------------------

    if lst >= 39 or uhi >= 4:

        interventions.extend([
            "Cooling Shelters",
            "Heat Action Plan",
            "Emergency Drinking Water Stations"
        ])

    # -----------------------
    # Remove duplicates
    # -----------------------

    interventions = list(dict.fromkeys(interventions))

    if len(interventions) == 0:

        interventions = [
            "Regular Green Space Maintenance",
            "Urban Heat Monitoring"
        ]

    return {

        "Priority": priority,

        "Recommended Interventions": interventions,

        "Expected Temperature Reduction": cooling,

        "Implementation Time": timeline

    }