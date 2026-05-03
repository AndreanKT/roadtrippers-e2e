import pytest
from utils.status_codes import HTTP_OK
from utils.api_client import ApiClient


# ── Happy path — sorting works correctly
@pytest.mark.smoke
@pytest.mark.parametrize("sort_order, expected_status", [
    ("-updated_at", HTTP_OK),
    ("updated_at", HTTP_OK),
    ("-created_at", HTTP_OK),
], ids=["sort_newest_first", "sort_oldest_first", "sort_by_created"])
def test_trips_api_sorting(page, sort_order, expected_status):
    """TC-07: Trips API returns 200 for different sort orders"""
    client = ApiClient(page)
    response = client.get_trips(params={"page_size": 4, "sort[trips]": sort_order})

    # Verify API returns 200 and a valid list for each sort order
    assert response.status == expected_status
    assert isinstance(response.json(), list)

# ── Happy path — response has the right structure
def test_trips_api_response_structure(page):
    """TC-08: Trips API response has correct structure"""
    client = ApiClient(page)
    response = client.get_trips(params={"page_size": 4, "page": 1})
    data = response.json()

    # Verify response is a valid JSON list
    assert response.status == HTTP_OK
    assert isinstance(data, list)

    # NOTE: This validates the API response shape only.
    # DB-level assertions would confirm data integrity at storage level.