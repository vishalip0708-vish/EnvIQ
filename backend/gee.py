import ee


def connect():
    ee.Initialize(project="hackathon-500108")
    print("✅ Google Earth Engine Connected")