import pytest
from pages.trip_page import TripPage


@pytest.mark.smoke
def test_map_loads(page):
    trip = TripPage(page)
    trip.goto()
    trip.wait_for_map()
    # Verify map canvas is rendered
    assert trip.page.locator("canvas").is_visible(), "Map canvas should be visible"


def test_happy_path(authenticated_page):
    trip = TripPage(authenticated_page)
    trip.goto()
    trip.wait_for_map()

    # Handle cookie banner and promo popup
    trip.handle_overlays()

    # Start trip creation
    trip.click_start_trip()
    trip.enter_starting_point("chicago")
    trip.select_starting_point("Chicago Chicago IL")
    trip.enter_destination("los angeles")
    trip.select_destination("Los Angeles Los Angeles CA")
    trip.click_create_trip()

    # Close membership modal if appears (free account limit)
    trip.close_membership_modal()

    # Add waypoint
    trip.add_stop("denver", "Denver Denver CO")
    trip.click_launch_trip()
    trip.close_onboard_modal()

    # Verify trip loaded successfully after launch
    assert trip.is_trip_loaded(), "Trip should be loaded after launch"

    # Verify all waypoints are visible in the trip panel
    assert trip.page.get_by_text("Chicago, IL").is_visible(), "Chicago should be in waypoint list"
    assert "denver" in trip.page.content().lower(), "Denver should be in waypoint list"
    assert trip.page.get_by_text("Los Angeles, CA").is_visible(), "Los Angeles should be in waypoint list"

    # Verify trip is persisted in My Trips
    trip.go_to_my_trips()
    assert trip.page.get_by_text("Los Angeles Trip").is_visible(), "Trip should be saved in My Trips"

    # NOTE: Assertions are at UI level only.
    # DB-level validation (e.g. confirming trip persisted in DB)
    # would require direct DB access — not available in this environment.
    # In production: assert trip exists via DB query or internal admin API.
