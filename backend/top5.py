import ee
from place_lookup import get_place_name


def get_top5_hotspots(lst, boundary):

    # Only keep areas above 40°C
    hotspot_mask = lst.gt(40)

    hotspot_lst = lst.updateMask(hotspot_mask)

    points = (
        hotspot_lst.sample(
            region=boundary,
            scale=100,
            numPixels=1000,
            geometries=True
        )
        .sort("ST_B10", False)
        .limit(5)
    )

    features = points.getInfo()["features"]

    results = []

    for feature in features:

        lon = feature["geometry"]["coordinates"][0]
        lat = feature["geometry"]["coordinates"][1]

        place = get_place_name(lat, lon)

        results.append({
            "name": place,
            "temperature": round(
                feature["properties"]["ST_B10"], 2
            ),
            "latitude": lat,
            "longitude": lon
        })

    return results