from backend.gee import connect
from backend.boundary import get_district_boundary
from backend.preprocess import get_landsat_collection, get_best_image
from backend.lst import calculate_lst
from backend.utils import get_map_url

connect()

boundary = get_district_boundary("Coimbatore")

collection = get_landsat_collection(boundary)

image = get_best_image(collection)

lst = calculate_lst(image, boundary)

vis = {
    "min": 20,
    "max": 45,
    "palette": ["blue", "green", "yellow", "red"]
}

url = get_map_url(lst, vis)

print(url)