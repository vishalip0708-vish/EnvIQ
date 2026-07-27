import ee


def get_map_url(image, vis_params):
    """
    Convert an Earth Engine Image into a map tile URL.
    """

    map_id = image.getMapId(vis_params)

    return map_id["tile_fetcher"].url_format