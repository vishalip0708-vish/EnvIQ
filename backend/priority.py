import ee


def calculate_priority(uhi):
    """
    Classify hotspots into priority levels.
    """

    priority = (
        uhi.expression(
            "(uhi < 1) ? 1"
            ": (uhi < 2) ? 2"
            ": (uhi < 4) ? 3"
            ": 4",
            {
                "uhi": uhi
            }
        )
        .rename("Priority")
    )

    return priority
