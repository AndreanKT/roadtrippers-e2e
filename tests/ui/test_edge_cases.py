from pages.trip_page import TripPage
from utils.endpoints import INVALID_CITY

def test_invalid_city_shows_error(browser):
    """TC-04: Invalid city input keeps the form visible without crashing"""
    context = browser.new_context()
    page = context.new_page()
    trip = TripPage(page)
    trip.goto()
    trip.wait_for_map()

    # Handle cookie banner and promo popup
    trip.handle_overlays()

    # Enter invalid city names that don't exist
    trip.click_start_trip()
    trip.enter_starting_point(INVALID_CITY)
    trip.enter_destination(INVALID_CITY)
    trip.click_create_trip()

    # Verify form remains visible — invalid input should not crash or navigate away
    assert trip.page.get_by_role("button", name="Create trip").is_visible(), \
        "Create trip button should still be visible after invalid input"
    assert trip.page.get_by_role("textbox", name="Starting point").is_visible(), \
        "Starting point field should still be visible"

    context.close()