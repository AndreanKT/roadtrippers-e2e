import pytest
from utils.status_codes import HTTP_NOT_FOUND
from utils.api_client import ApiClient
from utils.endpoints import INVALID_USER_ID

# ── Negative — invalid user IDs should be rejected
@pytest.mark.parametrize("user_id, expected_status", [
    (INVALID_USER_ID, HTTP_NOT_FOUND),
], ids=["non_existing_user"])
def test_trips_api_invalid_user(page, user_id, expected_status):
    """TC-09: API rejects requests for non-existing users"""
    client = ApiClient(page)
    response = client.get_user_trips(user_id=user_id, params={"page_size": 4})

    # Verify non-existing user returns 404
    assert response.status == expected_status, \
        f"Expected {expected_status} but got {response.status}"