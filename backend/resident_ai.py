# ==========================================================
# Resident AI Chatbot
# EnvIQ
# ==========================================================

RESIDENT_QUESTIONS = [

    {
        "key": "residentType",
        "question": "👤 What type of resident are you?",
        "options": [
            "School Student",
            "College Student",
            "Working Professional",
            "Senior Citizen",
            "Parent with Young Children",
            "Homemaker",
            "Other"
        ]
    },

    {
        "key": "houseType",
        "question": "🏠 What type of house do you live in?",
        "options": [
            "Apartment",
            "Independent House",
            "Slum / Dense Settlement",
            "Gated Community"
        ]
    },

    {
        "key": "heatLevel",
        "question": "🌡️ How severe is the heat in your area?",
        "options": [
            "Low",
            "Moderate",
            "High",
            "Extreme"
        ]
    },

    {
        "key": "mainProblem",
        "question": "⚠️ Which problem affects your family the most?",
        "options": [
            "Indoor Heat",
            "Outdoor Heat",
            "Water Shortage",
            "Power Cuts",
            "Health Problems"
        ]
    },

    {
        "key": "vulnerableGroup",
        "question": "❤️ Does your family include any vulnerable people?",
        "options": [
            "Children",
            "Senior Citizens",
            "Pregnant Women",
            "Persons with Disabilities",
            "None"
        ]
    },

    {
        "key": "budget",
        "question": "💰 What is your budget for cooling improvements?",
        "options": [
            "Less than ₹10,000",
            "₹10,000 - ₹50,000",
            "₹50,000 - ₹2 Lakhs",
            "Above ₹2 Lakhs"
        ]
    },

    {
        "key": "objective",
        "question": "🎯 What is your primary objective?",
        "options": [
            "Reduce Indoor Temperature",
            "Reduce Electricity Bill",
            "Improve Family Health",
            "Increase Greenery",
            "Save Water"
        ]
    }

]


# ==========================================================
# Return Questions
# ==========================================================

def get_resident_questions():
    return RESIDENT_QUESTIONS


# ==========================================================
# Recommendation Engine
# ==========================================================

def generate_resident_recommendation(
    answers,
    analysis,
    root_cause,
    affected_population,
    cooling_recommendation
):

    recommendations = []

    heat_score = analysis.get("heatScore", 0)
    lst = analysis.get("averageLST", 0)
    ndvi = analysis.get("ndvi", 0)

    primary = root_cause.get("Primary Cause", "Unknown")

    resident_type = answers.get("residentType", "")
    house_type = answers.get("houseType", "")
    heat_level = answers.get("heatLevel", "")
    main_problem = answers.get("mainProblem", "")
    vulnerable = answers.get("vulnerableGroup", "")
    budget = answers.get("budget", "")
    objective = answers.get("objective", "")

    # =====================================================
    # Heat Risk
    # =====================================================

    if heat_score >= 80:
        recommendations.append(
            "🔴 Your area has an extremely high heat risk. Immediate cooling measures are recommended."
        )

    elif heat_score >= 60:
        recommendations.append(
            "🟠 Your area has a high heat risk. Cooling interventions should be implemented soon."
        )

    else:
        recommendations.append(
            "🟢 Your area currently has a moderate heat risk."
        )

    # =====================================================
    # Root Cause
    # =====================================================

    if primary == "Low Vegetation":

        recommendations.extend([
            "🌳 Plant native shade trees around your house.",
            "🌿 Create rooftop or balcony gardens.",
            "🌱 Increase home greenery wherever possible."
        ])

    elif primary == "Dense Built-up Area":

        recommendations.extend([
            "🏠 Apply cool roof coating.",
            "🪟 Install reflective window films.",
            "🌞 Use light-coloured exterior paint."
        ])

    elif primary == "Low Water Availability":

        recommendations.extend([
            "💧 Install rainwater harvesting.",
            "🚰 Reduce unnecessary outdoor water use.",
            "🌧 Reuse greywater for gardening."
        ])

    # =====================================================
    # Resident Type
    # =====================================================

    if resident_type == "School Student":

        recommendations.extend([
            "🎒 Carry a water bottle every day.",
            "🧢 Wear a cap while walking outdoors.",
            "🌳 Stay in shaded places during lunch breaks."
        ])

    elif resident_type == "College Student":

        recommendations.extend([
            "🥤 Drink at least 2–3 litres of water daily.",
            "🚲 Avoid travelling during afternoon heat.",
            "😴 Maintain proper sleep during summer."
        ])

    elif resident_type == "Working Professional":

        recommendations.extend([
            "🏢 Improve indoor ventilation.",
            "💧 Stay hydrated throughout working hours.",
            "🌤 Avoid outdoor meetings during peak heat."
        ])

    elif resident_type == "Senior Citizen":

        recommendations.extend([
            "❤️ Stay indoors during heat waves.",
            "🥤 Drink water regularly.",
            "🏥 Monitor heat-related symptoms."
        ])

    elif resident_type == "Parent with Young Children":

        recommendations.extend([
            "👶 Keep children hydrated.",
            "🧴 Apply sunscreen before outdoor activities.",
            "🌳 Encourage indoor play during peak heat."
        ])

    # =====================================================
    # House Type
    # =====================================================

    if house_type == "Apartment":

        recommendations.append(
            "🏢 Use balcony plants and reflective curtains."
        )

    elif house_type == "Independent House":

        recommendations.append(
            "🌳 Plant shade trees around your home."
        )

    elif house_type == "Slum / Dense Settlement":

        recommendations.append(
            "🏘 Community cool roofs and shaded walkways are recommended."
        )

    # =====================================================
    # Budget
    # =====================================================

    if budget == "Less than ₹10,000":

        recommendations.extend([
            "✅ Use reflective curtains.",
            "✅ Improve natural ventilation.",
            "✅ Plant potted plants."
        ])

    elif budget == "₹10,000 - ₹50,000":

        recommendations.extend([
            "✅ Install cool roof paint.",
            "✅ Plant 5-10 shade trees.",
            "✅ Install reflective window film."
        ])

    elif budget == "₹50,000 - ₹2 Lakhs":

        recommendations.extend([
            "✅ Rooftop garden.",
            "✅ Rainwater harvesting.",
            "✅ Solar ventilation."
        ])

    else:

        recommendations.extend([
            "✅ Green roof system.",
            "✅ Rooftop solar.",
            "✅ Smart home cooling."
        ])

    # =====================================================
    # Objective
    # =====================================================

    if objective == "Reduce Indoor Temperature":

        recommendations.append(
            "❄ Improve insulation and install cool roofing."
        )

    elif objective == "Reduce Electricity Bill":

        recommendations.append(
            "⚡ Install energy-efficient fans and LED lighting."
        )

    elif objective == "Improve Family Health":

        recommendations.append(
            "🏥 Improve ventilation and monitor indoor temperature."
        )

    elif objective == "Increase Greenery":

        recommendations.append(
            "🌳 Develop a home garden using native plants."
        )

    elif objective == "Save Water":

        recommendations.append(
            "💧 Install rainwater harvesting and drip irrigation."
        )

    # =====================================================
    # Health Recommendations
    # =====================================================

    recommendations.extend([
        "🥤 Drink plenty of water every day.",
        "🧢 Avoid outdoor activity between 12 PM and 3 PM.",
        "🪟 Open windows during early morning and night.",
        "🌳 Spend time in shaded areas whenever possible.",
        "👶 Give extra attention to children and senior citizens during heat waves."
    ])

    # =====================================================
    # Final Response
    # =====================================================

    return {

        "title": "🏠 Personalized Residential Cooling Plan",

        "heatScore": round(heat_score, 1),

        "averageLST": round(lst, 1),

        "NDVI": round(ndvi, 2),

        "primaryCause": primary,

        "recommendations": recommendations,

        "expectedCooling": "2°C - 5°C",

        "implementationTime": "1 - 3 Months",

        "priority": cooling_recommendation.get("Priority", "Moderate")

    }