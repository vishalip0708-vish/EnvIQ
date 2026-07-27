import ee


def get_place_name(lat, lon):

    try:
        places = ee.FeatureCollection("FAO/GAUL/2015/level2")

        point = ee.Geometry.Point([lon, lat])

        feature = places.filterBounds(point).first()

        if feature is None:
            return "Unknown"

        info = feature.getInfo()

        if info is None:
            return "Unknown"

        props = info["properties"]

        return props.get("ADM2_NAME", props.get("ADM1_NAME", "Unknown"))

    except Exception:
        return "Unknown"