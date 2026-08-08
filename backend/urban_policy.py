# ==========================================================
# Urban Planner & Policy Maker AI
# ==========================================================

URBAN_POLICY_QUESTIONS = [

    {
        "id": 1,
        "key": "cityZone",
        "question": "🏙️ Which city zone are you planning to improve?",
        "options": [
            "Residential",
            "Commercial",
            "Industrial",
            "Mixed Use",
            "City Centre"
        ]
    },

    {
        "id": 2,
        "key": "landType",
        "question": "📍 What is the land use type?",
        "options": [
            "Highly Built-up",
            "Moderately Built-up",
            "Green Area",
            "Vacant Land",
            "Waterfront"
        ]
    },

    {
        "id": 3,
        "key": "objective",
        "question": "🎯 What is your primary planning objective?",
        "options": [
            "Reduce Urban Heat",
            "Increase Green Cover",
            "Improve Public Health",
            "Reduce Flood Risk",
            "Climate Resilience"
        ]
    },

    {
        "id": 4,
        "key": "budget",
        "question": "💰 What is the available project budget?",
        "options": [
            "Less than ₹50 Lakhs",
            "₹50 Lakhs - ₹2 Crores",
            "₹2 - ₹10 Crores",
            "Above ₹10 Crores"
        ]
    },

    {
        "id": 5,
        "key": "timeline",
        "question": "⏳ Expected project timeline?",
        "options": [
            "0-6 Months",
            "6-12 Months",
            "1-3 Years",
            "More than 3 Years"
        ]
    },

    {
        "id": 6,
        "key": "infrastructure",
        "question": "🏗️ Which infrastructure can be modified?",
        "options": [
            "Roads",
            "Buildings",
            "Parks",
            "Drainage",
            "All of the Above"
        ]
    },

    {
        "id": 7,
        "key": "sustainability",
        "question": "🌱 Which sustainability goal is your highest priority?",
        "options": [
            "Carbon Reduction",
            "Urban Cooling",
            "Water Conservation",
            "Energy Efficiency",
            "Public Health"
        ]
    }

]


# ==========================================================
# Return Questions
# ==========================================================

def get_urban_policy_questions():
    return URBAN_POLICY_QUESTIONS
# ==========================================================
# Recommendation Engine
# ==========================================================

def generate_urban_policy_recommendation(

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
    # User Inputs
    # --------------------------------------------------

    city_zone = answers.get("cityZone", "")
    land_type = answers.get("landType", "")
    objective = answers.get("objective", "")
    budget = answers.get("budget", "")
    timeline = answers.get("timeline", "")
    infrastructure = answers.get("infrastructure", "")
    sustainability = answers.get("sustainability", "")

    # --------------------------------------------------
    # Current Heat Analysis
    # --------------------------------------------------

    recommendations.append(
        f"🔥 Predicted Heat Score : {round(heat_score,1)}"
    )

    recommendations.append(
        f"🌡 Average Land Surface Temperature : {round(lst,1)} °C"
    )

    recommendations.append(
        f"🌳 Average NDVI : {round(ndvi,2)}"
    )

    recommendations.append(
        f"🧠 Primary Heat Driver : {primary}"
    )

    # --------------------------------------------------
    # Heat Risk Assessment
    # --------------------------------------------------

    if heat_score >= 80:

        recommendations.append(
            "🔴 This zone is under extremely high urban heat stress. Immediate large-scale mitigation is recommended."
        )

    elif heat_score >= 60:

        recommendations.append(
            "🟠 High urban heat exposure detected. Cooling infrastructure should be implemented soon."
        )

    else:

        recommendations.append(
            "🟢 Moderate heat conditions detected. Preventive cooling strategies are recommended."
        )

    # --------------------------------------------------
    # Root Cause Recommendations
    # --------------------------------------------------

    if primary == "Dense Built-up Area":

        recommendations.extend([

            "🏢 Increase cool roof adoption across public buildings.",

            "🛣 Replace asphalt with reflective pavements.",

            "🌳 Create urban green corridors.",

            "🌿 Develop pocket parks."

        ])

    elif primary == "Low Vegetation":

        recommendations.extend([

            "🌳 Launch city-wide tree plantation.",

            "🌱 Increase roadside greenery.",

            "🏞 Protect existing parks.",

            "🌿 Promote urban forests."

        ])

    elif primary == "Low Water Availability":

        recommendations.extend([

            "💧 Restore lakes and ponds.",

            "🌧 Construct rainwater harvesting systems.",

            "♻ Promote recycled water reuse.",

            "🏞 Protect wetlands."

        ])

    # --------------------------------------------------
    # City Zone Recommendation
    # --------------------------------------------------

    if city_zone == "Residential":

        recommendations.extend([

            "🏠 Promote cool roofs in residential buildings.",

            "🌳 Increase neighborhood tree cover.",

            "🚶 Develop shaded pedestrian pathways."

        ])

    elif city_zone == "Commercial":

        recommendations.extend([

            "🏢 Encourage green roofs.",

            "🅿 Replace parking asphalt with reflective paving.",

            "🌿 Develop vertical gardens."

        ])

    elif city_zone == "Industrial":

        recommendations.extend([

            "🏭 Develop industrial green buffers.",

            "🌳 Increase roadside vegetation.",

            "☀ Encourage rooftop solar."

        ])

    elif city_zone == "Mixed Use":

        recommendations.extend([

            "🌿 Integrate parks with commercial zones.",

            "🚲 Improve cycling corridors.",

            "🌳 Increase urban tree canopy."

        ])

    elif city_zone == "City Centre":

        recommendations.extend([

            "🏙 Expand shaded public spaces.",

            "🌳 Increase street-side vegetation.",

            "🛣 Install cool pavements."

        ])
            # --------------------------------------------------
    # Land Type Recommendation
    # --------------------------------------------------

    if land_type == "Highly Built-up":

        recommendations.extend([
            "🏢 Introduce mandatory cool roof regulations.",
            "🌳 Increase roadside tree plantation.",
            "🛣 Replace conventional asphalt with reflective pavements."
        ])

    elif land_type == "Moderately Built-up":

        recommendations.extend([
            "🌿 Increase neighborhood green spaces.",
            "🚲 Promote shaded cycling and walking paths.",
            "🏞 Develop community parks."
        ])

    elif land_type == "Green Area":

        recommendations.extend([
            "🌳 Protect existing vegetation.",
            "🌱 Prevent unnecessary land conversion.",
            "🏞 Expand biodiversity parks."
        ])

    elif land_type == "Vacant Land":

        recommendations.extend([
            "🌳 Convert vacant land into urban forests.",
            "🏞 Develop public parks.",
            "💧 Construct rainwater harvesting ponds."
        ])

    elif land_type == "Waterfront":

        recommendations.extend([
            "💧 Restore lakes and rivers.",
            "🌿 Preserve riparian vegetation.",
            "🚶 Create shaded waterfront walkways."
        ])

    # --------------------------------------------------
    # Planning Objective Recommendation
    # --------------------------------------------------

    if objective == "Reduce Urban Heat":

        recommendations.extend([
            "🌳 Develop large-scale urban green corridors.",
            "🏠 Promote cool roof technologies.",
            "🛣 Increase reflective pavements."
        ])

    elif objective == "Increase Green Cover":

        recommendations.extend([
            "🌱 Launch city-wide tree plantation drives.",
            "🌳 Develop urban forests.",
            "🌿 Encourage vertical gardens."
        ])

    elif objective == "Improve Public Health":

        recommendations.extend([
            "🏥 Build shaded public spaces near hospitals.",
            "🏫 Increase tree cover around schools.",
            "📢 Launch heat-health awareness campaigns."
        ])

    elif objective == "Reduce Flood Risk":

        recommendations.extend([
            "💧 Improve stormwater drainage.",
            "🌧 Increase permeable surfaces.",
            "🏞 Restore wetlands."
        ])

    elif objective == "Climate Resilience":

        recommendations.extend([
            "📡 Deploy city-wide climate monitoring.",
            "🌍 Develop resilient urban infrastructure.",
            "🌿 Integrate nature-based solutions."
        ])

    # --------------------------------------------------
    # Budget Recommendation
    # --------------------------------------------------

    if budget == "Less than ₹50 Lakhs":

        recommendations.extend([
            "💰 Focus on pilot cool roof projects.",
            "🌳 Prioritize roadside tree plantation.",
            "🌿 Improve existing parks."
        ])

    elif budget == "₹50 Lakhs - ₹2 Crores":

        recommendations.extend([
            "🏞 Develop neighborhood parks.",
            "🛣 Install reflective pavements.",
            "🌳 Increase green corridors."
        ])

    elif budget == "₹2 - ₹10 Crores":

        recommendations.extend([
            "🏙 Develop district-scale cooling infrastructure.",
            "💧 Restore lakes and water bodies.",
            "🌿 Expand urban forests."
        ])

    elif budget == "Above ₹10 Crores":

        recommendations.extend([
            "🌍 Implement city-wide cooling master plans.",
            "📡 Deploy IoT heat monitoring systems.",
            "🤖 Build AI-based urban heat monitoring platforms."
        ])

    # --------------------------------------------------
    # Infrastructure Recommendation
    # --------------------------------------------------

    if infrastructure == "Roads":

        recommendations.extend([
            "🛣 Replace asphalt with cool pavements.",
            "🌳 Plant shade trees along roads.",
            "🚲 Develop dedicated cycling corridors."
        ])

    elif infrastructure == "Buildings":

        recommendations.extend([
            "🏠 Implement cool roof policies.",
            "🪟 Promote reflective building materials.",
            "🌿 Encourage rooftop gardens."
        ])

    elif infrastructure == "Parks":

        recommendations.extend([
            "🌳 Increase tree density.",
            "💧 Install smart irrigation systems.",
            "🪑 Create shaded seating areas."
        ])

    elif infrastructure == "Drainage":

        recommendations.extend([
            "💧 Upgrade stormwater drainage.",
            "🌧 Promote rainwater harvesting.",
            "🏞 Restore natural waterways."
        ])

    elif infrastructure == "All of the Above":

        recommendations.extend([
            "🏙 Execute an integrated city-wide cooling strategy.",
            "🌳 Combine green infrastructure with smart technologies.",
            "📊 Monitor implementation using satellite imagery."
        ])

    # --------------------------------------------------
    # Sustainability Recommendation
    # --------------------------------------------------

    if sustainability == "Carbon Reduction":

        recommendations.append(
            "🌍 Promote low-carbon urban infrastructure and renewable energy."
        )

    elif sustainability == "Urban Cooling":

        recommendations.append(
            "🌳 Expand urban forests and cool roof implementation."
        )

    elif sustainability == "Water Conservation":

        recommendations.append(
            "💧 Increase rainwater harvesting and water reuse."
        )

    elif sustainability == "Energy Efficiency":

        recommendations.append(
            "⚡ Encourage energy-efficient public buildings and smart lighting."
        )

    elif sustainability == "Public Health":

        recommendations.append(
            "🏥 Develop heat-resilient public spaces to protect vulnerable populations."
        )

    # --------------------------------------------------
    # Final Response
    # --------------------------------------------------

    return {

        "title": "🏙️ Personalized Urban Cooling Strategy",

        "heatScore": round(heat_score, 1),

        "averageLST": round(lst, 1),

        "NDVI": round(ndvi, 2),

        "primaryCause": primary,

        "recommendations": recommendations,

        "expectedCooling": "3°C - 6°C",

        "implementationTime": timeline if timeline else "1-3 Years",

        "priority": cooling_recommendation.get("Priority", "High")

    }