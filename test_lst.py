from backend.gee import connect
from backend.boundary import get_district_boundary
from backend.preprocess import get_landsat_collection, get_best_image
from backend.lst import calculate_lst

connect()

boundary = get_district_boundary("Coimbatore")

collection = get_landsat_collection(boundary)

image = get_best_image(collection)

lst = calculate_lst(image, boundary)

print(lst.getInfo())