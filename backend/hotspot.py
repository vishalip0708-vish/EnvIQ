import ee


def detect_hotspots(uhi):
    """
    Detect Urban Heat Island hotspots.
    Areas with UHI > 3°C are considered hotspots.
    """

    hotspots = (
        uhi.gt(3)
        .selfMask()
        .rename("Hotspots")
    )

    return hotspots