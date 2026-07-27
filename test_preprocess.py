from backend.gee import connect
from backend.boundary import get_district_boundary
from backend.preprocess import get_landsat_collection, get_best_image

connect()

boundary = get_district_boundary("Coimbatore")

collection = get_landsat_collection(boundary)

image = get_best_image(collection)

print(image.getInfo())