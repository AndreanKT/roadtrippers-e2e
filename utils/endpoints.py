import os
from dotenv import load_dotenv

load_dotenv()

# ── Environment variables
BASE_URL = os.getenv("BASE_URL")
USER_ID = os.getenv("USER_ID")

# ── Test data constants
INVALID_USER_ID = 999999999 # Non-existing user — used for negative API tests
INVALID_CITY = "Xyzabcqwerty123" # Non-existing city — used for edge case UI tests

# ── API endpoints
TRIPS_ENDPOINT = f"/api/v2/users/{USER_ID}/trips"