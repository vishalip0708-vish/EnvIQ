import ee


def get_landsat_collection(boundary):

    collection = (
        ee.ImageCollection(
            "LANDSAT/LC08/C02/T1_L2"
        )
        .filterBounds(boundary)
        .filterDate(
            "2023-01-01",
            "2025-12-31"
        )
        .filter(
            ee.Filter.lt(
                "CLOUD_COVER",
                80
            )
        )
    )

    return collection


def get_best_image(collection):

    image = (
        collection
        .median()
    )

    return image

