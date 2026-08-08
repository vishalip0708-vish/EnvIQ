import ee


def calculate_ndvi(image, boundary):

    return (
        image.normalizedDifference(
            ["SR_B5", "SR_B4"]
        )
        .rename("NDVI")
        .clip(boundary)
    )


def calculate_ndbi(image, boundary):

    return (
        image.normalizedDifference(
            ["SR_B6", "SR_B5"]
        )
        .rename("NDBI")
        .clip(boundary)
    )


def calculate_ndwi(image, boundary):

    return (
        image.normalizedDifference(
            ["SR_B3", "SR_B5"]
        )
        .rename("NDWI")
        .clip(boundary)
    )