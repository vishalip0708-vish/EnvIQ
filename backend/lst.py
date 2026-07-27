import ee


def calculate_lst(image, boundary):

    lst = (
        image.select("ST_B10")
        .multiply(0.00341802)
        .add(149.0)
        .subtract(273.15)
        .clip(boundary)
    )

    return lst