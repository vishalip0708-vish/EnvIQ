from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="enviq")


def get_location_name(lat, lon):
    try:
        location = geolocator.reverse(
            (lat, lon),
            exactly_one=True
        )

        if location is None:
            return "Unknown"

        address = location.raw.get("address", {})

        if "suburb" in address:
            return address["suburb"]

        if "neighbourhood" in address:
            return address["neighbourhood"]

        if "city_district" in address:
            return address["city_district"]

        if "village" in address:
            return address["village"]

        if "town" in address:
            return address["town"]

        if "city" in address:
            return address["city"]

        return "Unknown"

    except Exception as e:
        print(e)
        return "Unknown"