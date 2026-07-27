import ee


def authenticate():
    ee.Authenticate()


def initialize():
    ee.Initialize(project="hackathon-500108")


def connect():
    try:
        initialize()
        print("✅ Google Earth Engine Connected")

    except Exception:
        authenticate()
        initialize()
        print("✅ Google Earth Engine Connected")