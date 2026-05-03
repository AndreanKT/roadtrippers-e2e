from utils.thresholds import MAP_TIMEOUT, DEFAULT_TIMEOUT, SHORT_TIMEOUT
from utils.logger import get_logger


class TripPage:
    def __init__(self, page):
        self.page = page
        self.logger = get_logger(__name__)

    def goto(self):
        self.logger.info("Navigating to Roadtrippers")
        self.page.goto("https://maps.roadtrippers.com")

    def wait_for_map(self):
        self.logger.info("Waiting for map to load")
        self.page.wait_for_selector("canvas", timeout=MAP_TIMEOUT)

    def handle_overlays(self):
        self.logger.info("Handling overlays — cookies and promo")
        try:
            self.page.get_by_role("button", name="Accept All Cookies").wait_for(state="visible", timeout=SHORT_TIMEOUT)
            self.page.get_by_role("button", name="Accept All Cookies").click()
            self.page.locator('.onetrust-pc-dark-filter').wait_for(state="hidden", timeout=SHORT_TIMEOUT)
        except:
            pass
        try:
            frame = self.page.frame_locator('iframe[title="Message"]')
            frame.get_by_role("button").first.wait_for(state="visible", timeout=SHORT_TIMEOUT)
            frame.get_by_role("button").first.click()
            self.page.locator('#gist-overlay').wait_for(state="hidden", timeout=SHORT_TIMEOUT)
        except:
            pass

    def click_start_trip(self):
        self.logger.info("Clicking Start Trip")
        self.page.locator('.onetrust-pc-dark-filter').wait_for(state="hidden", timeout=SHORT_TIMEOUT)
        self.page.get_by_role("button", name="Start Trip").click()

    def enter_starting_point(self, location):
        self.logger.info(f"Entering starting point: {location}")
        self.page.get_by_role("textbox", name="Starting point").wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        self.page.get_by_role("textbox", name="Starting point").fill(location)

    def select_starting_point(self, city):
        self.logger.info(f"Selecting starting point: {city}")
        self.page.get_by_role("button", name=city).first.click()

    def enter_destination(self, location):
        self.logger.info(f"Entering destination: {location}")
        self.page.get_by_role("textbox", name="Destination").wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        self.page.get_by_role("textbox", name="Destination").fill(location)

    def select_destination(self, city):
        self.logger.info(f"Selecting destination: {city}")
        self.page.get_by_role("button", name=city).first.click()

    def click_create_trip(self):
        self.logger.info("Clicking Create trip")
        self.page.get_by_role("button", name="Create trip").click()

    def close_membership_modal(self):
        self.logger.info("Closing membership modal")
        try:
            self.page.locator(".rt-button.rt-modal-close-button").wait_for(state="visible", timeout=SHORT_TIMEOUT)
            self.page.locator(".rt-button.rt-modal-close-button").click()
        except:
            pass

    def add_stop(self, location, city):
        self.logger.info(f"Adding stop: {location}")
        self.page.get_by_role("textbox", name="Add stops").wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        self.page.get_by_role("textbox", name="Add stops").fill(location)
        self.page.get_by_role("button", name=city).first.click()

    def click_launch_trip(self):
        self.logger.info("Clicking Launch trip")
        self.page.get_by_role("button", name="Launch trip").wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        self.page.get_by_role("button", name="Launch trip").click()

    def close_onboard_modal(self):
        self.logger.info("Closing onboard modal")
        try:
            self.page.locator(".rt-button.rt-modal-close-button").wait_for(state="visible", timeout=SHORT_TIMEOUT)
            self.page.locator(".rt-button.rt-modal-close-button").click()
        except:
            pass

    def is_trip_loaded(self):
        self.logger.info("Checking if trip is loaded")
        return self.page.get_by_role("button", name="Close trip").is_visible()

    def go_to_my_trips(self):
        self.logger.info("Navigating to My trips")
        self.page.get_by_role("button", name="My trips").click()
        self.page.get_by_role("button", name="Sign up").or_(
            self.page.get_by_text("Los Angeles Trip")
        ).first.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)

    def is_trip_saved(self, trip_name):
        self.logger.info(f"Checking if trip is saved: {trip_name}")
        return self.page.get_by_role("link", name=trip_name).is_visible()

    def delete_current_trip(self):
        self.logger.info("Deleting current trip")
        try:
            import re
            self.page.locator("#map-details").get_by_role("button").filter(
                has_text=re.compile(r"^$")
            ).first.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
            self.page.locator("#map-details").get_by_role("button").filter(
                has_text=re.compile(r"^$")
            ).first.click()
            self.page.get_by_role("button", name="Delete Trip").wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
            self.page.get_by_role("button", name="Delete Trip").click()
            self.page.get_by_role("button", name="Delete").wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
            self.page.get_by_role("button", name="Delete").click()
        except Exception as e:
            self.logger.warning(f"Could not delete trip: {e}")