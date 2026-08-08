from cooling_data import COOLING_STRATEGIES


def recommend_strategy(
    budget=None,
    timeline=None,
    area_type=None,
    primary_cause=None,
):
    """
    Returns the best cooling strategies based on
    budget, timeline, area type and root cause.
    """

    # ----------------------------
    # Timeline Conversion
    # ----------------------------
    try:
        timeline = int(float(timeline))
    except (TypeError, ValueError):
        timeline = 12

    recommendations = []

    for strategy in COOLING_STRATEGIES:

        # Budget filter
        if budget is not None:
            if strategy["cost_per_sqkm"] > budget:
                continue

        # Timeline filter
        if strategy["timeline"] > timeline:
            continue

        score = 0

        # Match area type
        if area_type:
            for item in strategy["best_for"]:
                if area_type.lower() in item.lower():
                    score += 2

        # Match primary cause
        if primary_cause:
            for item in strategy["best_for"]:
                if primary_cause.lower() in item.lower():
                    score += 3

        recommendations.append(
            {
                "strategy": strategy,
                "score": score
            }
        )

    recommendations.sort(
        key=lambda x: (
            x["score"],
            x["strategy"]["cooling"]
        ),
        reverse=True
    )

    return recommendations[:3]