import os
import pytest
import base64
import pytest_html
from playwright.sync_api import sync_playwright
from pages.trip_page import TripPage


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(storage_state="auth.json")
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def authenticated_page(browser):
    context = browser.new_context(storage_state="auth.json")
    page = context.new_page()
    yield page
    try:
        trip = TripPage(page)
        page.goto("https://maps.roadtrippers.com")
        page.get_by_role("button", name="My trips").click()
        page.wait_for_timeout(2000)
        trip.delete_current_trip()
    except Exception as e:
        pass
    context.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        page = item.funcargs.get("page") or item.funcargs.get("authenticated_page")
        if page and page.url != "about:blank":
            screenshot_bytes = page.screenshot()

            os.makedirs("reports/screenshots", exist_ok=True)
            screenshot_path = f"reports/screenshots/{item.name}.png"
            with open(screenshot_path, "wb") as f:
                f.write(screenshot_bytes)

            screenshot_base64 = base64.b64encode(screenshot_bytes).decode("utf-8")
            report.extras = getattr(report, "extras", [])
            report.extras.append(pytest_html.extras.image(screenshot_base64, "base64"))