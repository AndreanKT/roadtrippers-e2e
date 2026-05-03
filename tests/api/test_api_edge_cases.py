import pytest
from utils.status_codes import HTTP_OK
from utils.api_client import ApiClient

# ── Edge case — unusual but valid page sizes
@pytest.mark.parametrize("page_size, expected_status", [
    (1, HTTP_OK),
    (50, HTTP_OK),
], ids=["minimum_page_size", "large_page_size"])
def test_trips_api_edge_page_sizes(page, page_size, expected_status):
    """TC-10: API handles edge case page sizes correctly"""
    client = ApiClient(page)
    response = client.get_trips(params={"page_size": page_size, "page": 1})

    # Verify API handles edge case page sizes gracefully
    assert response.status == expected_status
    assert isinstance(response.json(), list)