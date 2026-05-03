import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
USER_ID = os.getenv("USER_ID")
INVALID_USER_ID = 999999999
INVALID_CITY = "Xyzabcqwerty123"

TRIPS_ENDPOINT = f"/api/v2/users/{USER_ID}/trips"