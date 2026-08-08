import ee


def calculate_thermal_equality(lst, boundary):

    stats = lst.reduceRegion(
        reducer=ee.Reducer.mean().combine(
            reducer2=ee.Reducer.stdDev(),
            sharedInputs=True
        ),
        geometry=boundary,
        scale=30,
        maxPixels=1e13
    ).getInfo()

    mean_temp = stats.get("ST_B10_mean", 0)
    std_temp = stats.get("ST_B10_stdDev", 0)

    if mean_temp == 0:
        score = 0
    else:
        score = round((std_temp / mean_temp) * 100, 2)

    return {
        "Average Temperature": round(mean_temp, 2),
        "Temperature Variation": round(std_temp, 2),
        "Thermal Inequality Score": score
    }