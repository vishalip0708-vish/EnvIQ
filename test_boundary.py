import ee

from backend.gee import connect
from backend.boundary import get_district_boundary

connect()

boundary = get_district_boundary("Coimbatore")

print(boundary.getInfo())