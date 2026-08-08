def analyze_affected_population(
    heat_score,
    lst,
    uhi,
    ndvi,
    root_cause
):

    # -----------------------------
    # Population Groups
    # -----------------------------

    children = 0
    adults = 0
    senior_citizens = 0
    outdoor_workers = 0


    # -----------------------------
    # Heat Score Impact
    # -----------------------------

    children += heat_score * 0.30
    adults += heat_score * 0.40
    senior_citizens += heat_score * 0.55
    outdoor_workers += heat_score * 0.65



    # -----------------------------
    # LST Impact
    # -----------------------------

    heat_effect = max(0, lst - 25)


    children += heat_effect * 2.0
    adults += heat_effect * 2.5
    senior_citizens += heat_effect * 3.5
    outdoor_workers += heat_effect * 4.0



    # -----------------------------
    # UHI Impact
    # -----------------------------

    children += uhi * 4
    adults += uhi * 5
    senior_citizens += uhi * 7
    outdoor_workers += uhi * 8



    # -----------------------------
    # Vegetation Cooling
    # -----------------------------

    cooling_effect = ndvi * 20


    children -= cooling_effect
    adults -= cooling_effect
    senior_citizens -= cooling_effect
    outdoor_workers -= cooling_effect



    # -----------------------------
    # Root Cause Influence
    # -----------------------------

    primary = root_cause.get(
        "Primary Cause",
        ""
    )


    if primary == "Low Vegetation":

        senior_citizens += 10
        outdoor_workers += 8


    elif primary == "Dense Built-up Area":

        adults += 8
        outdoor_workers += 12


    elif primary == "Low Water Availability":

        senior_citizens += 8



    # -----------------------------
    # Limit 0-100
    # -----------------------------

    children = max(0, min(100, children))
    adults = max(0, min(100, adults))
    senior_citizens = max(0, min(100, senior_citizens))
    outdoor_workers = max(0, min(100, outdoor_workers))



    # -----------------------------
    # Final Response
    # -----------------------------

    return {

        "Children": round(children,1),

        "Adults": round(adults,1),

        "Senior Citizens": round(senior_citizens,1),

        "Outdoor Workers": round(outdoor_workers,1)

    }