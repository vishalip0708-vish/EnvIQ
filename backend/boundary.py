import ee

def get_district_boundary(district_name):

    district_alias = {
        "Chengalpattu": "Kancheepuram",
        "Kallakurichi": "Viluppuram",
        "Mayiladuthurai": "Nagapattinam",
        "Ranipet": "Vellore",
        "Tenkasi": "Tirunelveli",
        "Tirupathur": "Vellore",
        "Tiruppur": "Coimbatore"
    }

    search_name = district_alias.get(
        district_name,
        district_name
    )

    districts = ee.FeatureCollection(
        "FAO/GAUL/2015/level2"
    )

    boundary = (
        districts
        .filter(
            ee.Filter.eq(
                "ADM1_NAME",
                "Tamil Nadu"
            )
        )
        .filter(
            ee.Filter.eq(
                "ADM2_NAME",
                search_name
            )
        )
        .geometry()
    )

    return boundary