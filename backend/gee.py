import os
import json
import ee
from google.oauth2 import service_account


def connect():
    credentials_json = os.getenv("GOOGLE_CREDENTIALS")

    if not credentials_json:
        raise RuntimeError("GOOGLE_CREDENTIALS environment variable is missing")

    try:
        # If Render variable contains normal JSON
        credentials_info = json.loads(credentials_json)

        credentials = service_account.Credentials.from_service_account_info(
            credentials_info,
            scopes=["https://www.googleapis.com/auth/earthengine"]
        )

        ee.Initialize(
            credentials=credentials,
            project="hackathon-500108"
        )

        print("✅ Google Earth Engine Connected")

    except Exception as e:
        print(f"❌ Google Earth Engine connection failed: {e}")
        raise