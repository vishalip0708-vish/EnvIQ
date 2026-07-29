import ee
import json
import os
from google.oauth2 import service_account

def connect():
    creds_json = json.loads(os.environ["GOOGLE_CREDENTIALS"])

    credentials = service_account.Credentials.from_service_account_info(
        creds_json,
        scopes=["https://www.googleapis.com/auth/earthengine"]
    )

    ee.Initialize(credentials=credentials, project="hackathon-500108")

    print("✅ Google Earth Engine Connected")