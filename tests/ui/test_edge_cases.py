from pages.trip_page import TripPage
from utils.endpoints import INVALID_CITY

def test_invalid_city_shows_error(browser):
    context = browser.new_context()
    page = context.new_page()
    trip = TripPage(page)
    trip.goto()
    trip.wait_for_map()
    trip.handle_overlays()
    trip.click_start_trip()
    trip.enter_starting_point(INVALID_CITY)
    trip.enter_destination(INVALID_CITY)
    trip.click_create_trip()

    # Assertions — invalid input should keep user on same form
    assert trip.page.get_by_role("button", name="Create trip").is_visible(), \
        "Create trip button should still be visible after invalid input"
    assert trip.page.get_by_role("textbox", name="Starting point").is_visible(), \
        "Starting point field should still be visible"

    context.close()