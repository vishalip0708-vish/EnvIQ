import ee


def calculate_uhi(lst):
    """
    Calculate Urban Heat Island (UHI)
    """

    mean_temperature = ee.Number(
        lst.reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=lst.geometry(),
            scale=30,
            maxPixels=1e13
        ).get("ST_B10")
    )

    uhi = lst.subtract(mean_temperature).rename("UHI")

    return uhi