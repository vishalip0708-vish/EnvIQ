import os
import json
import base64
import ee
from google.oauth2 import service_account


def connect():

    encoded_credentials = os.environ.get("GEE_SERVICE_ACCOUNT_BASE64")

    if not encoded_credentials:
        raise RuntimeError(
            "GEE_SERVICE_ACCOUNT_BASE64 environment variable is not set"
        )

    credentials_info = json.loads(
        base64.b64decode(encoded_credentials).decode("utf-8")
    )

    credentials = service_account.Credentials.from_service_account_info(
        credentials_info,
        scopes=["https://www.googleapis.com/auth/earthengine"]
    )

    ee.Initialize(
        credentials=credentials,
        project="hackathon-500108"
    )

    print("✅ Google Earth Engine Connected")