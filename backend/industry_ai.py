# ==========================================================
# Industry Representative AI
# EnvIQ
# ==========================================================

INDUSTRY_QUESTIONS = [

    {
        "key": "industryType",
        "question": "🏭 What type of industry do you represent?",
        "options": [
            "Manufacturing",
            "Textile",
            "Food Processing",
            "Automobile",
            "IT Park",
            "Warehouse",
            "Chemical",
            "Pharmaceutical",
            "Electronics",
            "Other"
        ]
    },

    {
        "key": "facilityType",
        "question": "🏢 What is your facility type?",
        "options": [
            "Factory",
            "Industrial Estate",
            "Office Building",
            "Warehouse",
            "Mixed Facility"
        ]
    },

    {
        "key": "heatChallenge",
        "question": "🌡️ What is your biggest heat-related challenge?",
        "options": [
            "High Indoor Temperature",
            "High Outdoor Temperature",
            "Worker Heat Stress",
            "High Energy Consumption",
            "Equipment Overheating"
        ]
    },

    {
        "key": "budget",
        "question": "💰 What is your available cooling budget?",
        "options": [
            "Less than ₹10 Lakhs",
            "₹10 Lakhs - ₹50 Lakhs",
            "₹50 Lakhs - ₹2 Crores",
            "Above ₹2 Crores"
        ]
    },

    {
        "key": "objective",
        "question": "🎯 What is your primary objective?",
        "options": [
            "Reduce Energy Cost",
            "Improve Worker Safety",
            "Reduce Indoor Heat",
            "Increase Sustainability",
            "Meet ESG Goals"
        ]
    },

    {
        "key": "timeline",
        "question": "📅 Expected implementation timeline?",
        "options": [
            "0-3 Months",
            "3-6 Months",
            "6-12 Months",
            "More than 1 Year"
        ]
    },

    {
        "key": "sustainability",
        "question": "🌱 Which sustainability initiative interests you the most?",
        "options": [
            "Solar Energy",
            "Green Roof",
            "Rainwater Harvesting",
            "Tree Plantation",
            "Waste Heat Recovery"
        ]
    }

]


# ==========================================================
# Return Questions
# ==========================================================

def get_industry_questions():
    return INDUSTRY_QUESTIONS
# ==========================================================
# Recommendation Engine
# ==========================================================

def generate_industry_recommendation(

    answers,
    analysis,
    root_cause,
    affected_population,
    cooling_recommendation

):

    recommendations = []

    # --------------------------------------------------
    # Heat Analysis
    # --------------------------------------------------

    heat_score = analysis.get("heatScore", 0)
    lst = analysis.get("averageLST", 0)
    ndvi = analysis.get("ndvi", 0)

    primary = root_cause.get("Primary Cause", "Unknown")

    # --------------------------------------------------
    # User Answers
    # --------------------------------------------------

    industry_type = answers.get("industryType", "")
    facility_type = answers.get("facilityType", "")
    heat_challenge = answers.get("heatChallenge", "")
    budget = answers.get("budget", "")
    objective = answers.get("objective", "")
    timeline = answers.get("timeline", "")
    sustainability = answers.get("sustainability", "")

    # --------------------------------------------------
    # Heat Analysis Summary
    # --------------------------------------------------

    recommendations.append(
        f"🔥 Predicted Heat Score : {round(heat_score,1)}"
    )

    recommendations.append(
        f"🌡 Average Land Surface Temperature : {round(lst,1)}°C"
    )

    recommendations.append(
        f"🌳 Average NDVI : {round(ndvi,2)}"
    )

    recommendations.append(
        f"🧠 Primary Heat Driver : {primary}"
    )

    # --------------------------------------------------
    # Heat Risk
    # --------------------------------------------------

    if heat_score >= 80:

        recommendations.append(
            "🔴 Your industrial area is under extremely high heat stress. Immediate mitigation measures are strongly recommended."
        )

    elif heat_score >= 60:

        recommendations.append(
            "🟠 The industrial area has high heat exposure. Cooling measures should be implemented soon."
        )

    else:

        recommendations.append(
            "🟢 The current heat risk is moderate but preventive cooling measures are still recommended."
        )

    # --------------------------------------------------
    # Root Cause Based Recommendation
    # --------------------------------------------------

    if primary == "Dense Built-up Area":

        recommendations.extend([

            "🏢 Apply cool roof coatings across industrial buildings.",

            "🅿 Replace asphalt parking lots with reflective paving.",

            "🌳 Develop green buffer zones around the factory.",

            "🌿 Install vertical gardens on building walls."

        ])

    elif primary == "Low Vegetation":

        recommendations.extend([

            "🌳 Plant native shade trees around the industrial campus.",

            "🌱 Develop green belts near factory boundaries.",

            "🌿 Increase landscaped open spaces."

        ])

    elif primary == "Low Water Availability":

        recommendations.extend([

            "💧 Install rainwater harvesting systems.",

            "♻ Reuse treated wastewater for landscaping.",

            "🚰 Reduce freshwater consumption."

        ])

    # --------------------------------------------------
    # Industry Type Recommendation
    # --------------------------------------------------

    if industry_type == "Manufacturing":

        recommendations.extend([

            "🏭 Install roof insulation to reduce indoor heat.",

            "❄ Improve ventilation near production areas.",

            "⚙ Monitor machinery temperature continuously."

        ])

    elif industry_type == "Textile":

        recommendations.extend([

            "🧵 Improve airflow inside production halls.",

            "❄ Upgrade HVAC systems.",

            "🌿 Plant trees around factory buildings."

        ])

    elif industry_type == "Food Processing":

        recommendations.extend([

            "🥶 Improve cold storage insulation.",

            "💨 Separate cooling zones from processing units.",

            "⚡ Reduce compressor heat losses."

        ])

    elif industry_type == "Automobile":

        recommendations.extend([

            "🚗 Install reflective roofing.",

            "🌳 Develop shaded parking areas.",

            "❄ Improve worker cooling stations."

        ])

    elif industry_type == "IT Park":

        recommendations.extend([

            "🖥 Improve energy-efficient cooling systems.",

            "🌳 Increase landscape greenery around buildings.",

            "☀ Install rooftop solar panels."

        ])

    elif industry_type == "Warehouse":

        recommendations.extend([

            "📦 Improve warehouse ventilation.",

            "🏠 Apply reflective roof coating.",

            "🌬 Install roof ventilators."

        ])
            # --------------------------------------------------
    # Facility Type Recommendation
    # --------------------------------------------------

    if facility_type == "Factory":

        recommendations.extend([
            "🏭 Install roof insulation and reflective roofing.",
            "💨 Improve cross ventilation throughout the factory.",
            "🌳 Create green buffer zones around the premises."
        ])

    elif facility_type == "Industrial Estate":

        recommendations.extend([
            "🌳 Develop common green corridors.",
            "🚲 Introduce shaded pedestrian pathways.",
            "💧 Build shared rainwater harvesting facilities."
        ])

    elif facility_type == "Office Building":

        recommendations.extend([
            "🏢 Install energy-efficient HVAC systems.",
            "🪟 Use reflective glass windows.",
            "🌿 Develop rooftop gardens."
        ])

    elif facility_type == "Warehouse":

        recommendations.extend([
            "📦 Install roof ventilators.",
            "❄ Apply reflective roof coatings.",
            "🌬 Improve natural air circulation."
        ])

    elif facility_type == "Mixed Facility":

        recommendations.extend([
            "🌳 Combine green infrastructure with cool roofing.",
            "⚡ Upgrade ventilation across all buildings.",
            "💧 Implement integrated water management."
        ])

    # --------------------------------------------------
    # Heat Challenge Recommendation
    # --------------------------------------------------

    if heat_challenge == "High Indoor Temperature":

        recommendations.extend([
            "❄ Upgrade indoor cooling systems.",
            "🏠 Install cool roof coatings.",
            "🌬 Increase natural ventilation."
        ])

    elif heat_challenge == "High Outdoor Temperature":

        recommendations.extend([
            "🌳 Plant dense shade trees around buildings.",
            "🅿 Use reflective paving in open spaces.",
            "🏞 Develop landscaped green zones."
        ])

    elif heat_challenge == "Worker Heat Stress":

        recommendations.extend([
            "🥤 Install drinking water stations.",
            "🧊 Provide shaded worker rest areas.",
            "🩺 Conduct regular heat stress awareness programs."
        ])

    elif heat_challenge == "High Energy Consumption":

        recommendations.extend([
            "☀ Install rooftop solar panels.",
            "⚡ Replace old equipment with energy-efficient systems.",
            "💡 Upgrade to LED lighting."
        ])

    elif heat_challenge == "Equipment Overheating":

        recommendations.extend([
            "🌬 Improve equipment room ventilation.",
            "❄ Install dedicated cooling systems.",
            "📡 Continuously monitor equipment temperature."
        ])

    # --------------------------------------------------
    # Objective Recommendation
    # --------------------------------------------------

    if objective == "Reduce Energy Cost":

        recommendations.extend([
            "⚡ Improve HVAC efficiency.",
            "☀ Install rooftop solar panels.",
            "💡 Upgrade to energy-efficient lighting."
        ])

    elif objective == "Improve Worker Safety":

        recommendations.extend([
            "🧊 Build shaded worker rest shelters.",
            "🥤 Provide drinking water stations.",
            "🩺 Implement heat-health monitoring."
        ])

    elif objective == "Reduce Indoor Heat":

        recommendations.extend([
            "🏠 Apply cool roof coating.",
            "🌬 Improve ventilation.",
            "❄ Upgrade industrial cooling systems."
        ])

    elif objective == "Increase Sustainability":

        recommendations.extend([
            "🌿 Develop green roofs.",
            "🌳 Increase industrial green cover.",
            "♻ Improve resource efficiency."
        ])

    elif objective == "Meet ESG Goals":

        recommendations.extend([
            "📊 Monitor carbon emissions.",
            "🌍 Publish sustainability reports.",
            "🌱 Invest in climate-resilient infrastructure."
        ])

    # --------------------------------------------------
    # Budget Recommendation
    # --------------------------------------------------

    if budget == "Less than ₹10 Lakhs":

        recommendations.extend([
            "💰 Focus on cool roofs.",
            "🌳 Plant native shade trees.",
            "🌬 Improve natural ventilation."
        ])

    elif budget == "₹10 Lakhs - ₹50 Lakhs":

        recommendations.extend([
            "☀ Install rooftop solar.",
            "❄ Upgrade ventilation systems.",
            "🅿 Reflective parking surfaces."
        ])

    elif budget == "₹50 Lakhs - ₹2 Crores":

        recommendations.extend([
            "🌳 Develop industrial green infrastructure.",
            "💧 Install rainwater harvesting.",
            "🌿 Green roof implementation."
        ])

    elif budget == "Above ₹2 Crores":

        recommendations.extend([
            "🤖 Deploy smart IoT cooling systems.",
            "📡 Real-time heat monitoring.",
            "🏭 Complete industrial cooling modernization."
        ])

    # --------------------------------------------------
    # Sustainability Recommendation
    # --------------------------------------------------

    if sustainability == "Solar Energy":

        recommendations.append(
            "☀ Install rooftop solar PV systems to reduce cooling energy demand."
        )

    elif sustainability == "Green Roof":

        recommendations.append(
            "🌿 Construct green roofs to lower building temperatures."
        )

    elif sustainability == "Rainwater Harvesting":

        recommendations.append(
            "💧 Build rainwater harvesting systems for landscape irrigation."
        )

    elif sustainability == "Tree Plantation":

        recommendations.append(
            "🌳 Increase tree plantation around industrial boundaries."
        )

    elif sustainability == "Waste Heat Recovery":

        recommendations.append(
            "♻ Install waste heat recovery systems to improve overall efficiency."
        )

    # --------------------------------------------------
    # Final Response
    # --------------------------------------------------

    return {

        "title": "🏭 Personalized Industrial Cooling Strategy",

        "heatScore": round(heat_score, 1),

        "averageLST": round(lst, 1),

        "NDVI": round(ndvi, 2),

        "primaryCause": primary,

        "recommendations": recommendations,

        "expectedCooling": "3°C - 7°C",

        "implementationTime": timeline if timeline else "6-12 Months",

        "priority": cooling_recommendation.get("Priority", "High")

    }