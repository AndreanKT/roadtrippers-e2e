from pages.trip_page import TripPage
import pytest

def test_unauthenticated_trip_not_saved(browser):
    context = browser.new_context()
    page = context.new_page()
    trip = TripPage(page)
    trip.goto()
    trip.wait_for_map()

    # Handle cookie banner and promo popup
    trip.handle_overlays()

    # Create a trip without being logged in
    trip.click_start_trip()
    trip.enter_starting_point("chicago")
    trip.select_starting_point("Chicago Chicago IL")
    trip.enter_destination("los angeles")
    trip.select_destination("Los Angeles Los Angeles CA")
    trip.click_create_trip()
    trip.click_launch_trip()
    trip.close_onboard_modal()
    trip.go_to_my_trips()

    # Verify unauthenticated user sees sign-up prompt
    assert trip.page.get_by_text("Don't lose your progress").is_visible(), \
        "Should show 'Don't lose your progress' warning"
    assert trip.page.get_by_text("Create an account to save trip").is_visible(), \
        "Should prompt user to create an account"
    assert trip.page.get_by_role("button", name="Sign up").is_visible(), \
        "Should show Sign up button"

    context.close()

def test_trip_limit_shows_membership_modal(authenticated_page):
    """TC-11: Free account shows membership modal when creating second trip"""
    trip = TripPage(authenticated_page)

    # Create first trip
    trip.goto()
    trip.wait_for_map()
    trip.handle_overlays()
    trip.click_start_trip()
    trip.enter_starting_point("chicago")
    trip.select_starting_point("Chicago Chicago IL")
    trip.enter_destination("los angeles")
    trip.select_destination("Los Angeles Los Angeles CA")
    trip.click_create_trip()
    trip.close_membership_modal()
    trip.click_launch_trip()
    trip.close_onboard_modal()
    trip.page.get_by_role("button", name="Close trip").click()

    # Close current trip and try to create a second one
    trip.click_start_trip()
    trip.enter_starting_point("new york")
    trip.select_starting_point("New York")
    trip.enter_destination("boston")
    trip.select_destination("Boston")
    trip.click_create_trip()

    # Verify membership modal appears — free accounts are limited to 1 trip
    assert trip.page.locator(".rt-button.rt-modal-close-button").first.is_visible(), \
        "Membership modal should appear on second trip creation"
