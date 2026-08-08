import ee
from google.oauth2 import service_account

def connect():

    SERVICE_ACCOUNT_FILE = "hackathon-500108-17065f695eaa.json"

    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=["https://www.googleapis.com/auth/earthengine"]
    )

    ee.Initialize(
        credentials=credentials,
        project="hackathon-500108"
    )

    print("✅ Google Earth Engine Connected")