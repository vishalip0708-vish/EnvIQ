from backend.gee import connect
from backend.boundary import get_district_boundary
from backend.preprocess import get_landsat_collection, get_best_image
from backend.lst import calculate_lst
from backend.uhi import calculate_uhi
from backend.hotspot import detect_hotspots

connect()

boundary = get_district_boundary("Coimbatore")

collection = get_landsat_collection(boundary)

image = get_best_image(collection)

lst = calculate_lst(image, boundary)

uhi = calculate_uhi(lst)

hotspots = detect_hotspots(uhi)

print(hotspots.getInfo())