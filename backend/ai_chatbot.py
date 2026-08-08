# ==========================================================
# EnvIQ AI Chatbot Router
# ==========================================================

from resident_ai import (
    get_resident_questions,
    generate_resident_recommendation
)

from urban_policy import (
    get_urban_policy_questions,
    generate_urban_policy_recommendation
)

from industry_ai import (
    get_industry_questions,
    generate_industry_recommendation
)

# ==========================================================
# Get Questions Based on User Type
# ==========================================================

def get_questions(user_type):

    if user_type == "Resident":
        return get_resident_questions()

    elif user_type == "Urban Planner & Policy Maker":
        return get_urban_policy_questions()

    elif user_type == "Industry Representative":
        return get_industry_questions()

    return []


# ==========================================================
# Generate Personalized Recommendation
# ==========================================================

def generate_chatbot_recommendation(
    user_type,
    answers,
    analysis,
    root_cause,
    affected_population,
    cooling_recommendation
):

    if user_type == "Resident":

        return generate_resident_recommendation(
            answers=answers,
            analysis=analysis,
            root_cause=root_cause,
            affected_population=affected_population,
            cooling_recommendation=cooling_recommendation
        )

    elif user_type == "Urban Planner & Policy Maker":

        return generate_urban_policy_recommendation(
            answers=answers,
            analysis=analysis,
            root_cause=root_cause,
            affected_population=affected_population,
            cooling_recommendation=cooling_recommendation
        )

    elif user_type == "Industry Representative":

        return generate_industry_recommendation(
            answers=answers,
            analysis=analysis,
            root_cause=root_cause,
            affected_population=affected_population,
            cooling_recommendation=cooling_recommendation
        )

    return {

        "title": "Invalid User",

        "recommendations": [

            "Please choose one of the following user types:",
            "• Resident",
            "• Urban Planner & Policy Maker",
            "• Industry Representative"

        ],

        "heatScore": 0,
        "averageLST": 0,
        "primaryCause": "Unknown",
        "expectedCooling": "-",
        "implementationTime": "-",
        "priority": "-"

    }