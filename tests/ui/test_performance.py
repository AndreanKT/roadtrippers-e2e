import time
import pytest
from pages.trip_page import TripPage
from utils.thresholds import MAX_MAP_LOAD_TIME, MAX_PAGE_LOAD_TIME, MS_MULTIPLIER

def test_map_load_performance(page):
    trip = TripPage(page)

    # Measure map load time
    start = time.time()
    trip.goto()
    trip.wait_for_map()
    elapsed = (time.time() - start) * MS_MULTIPLIER

    print(f"\nMap load time: {elapsed:.0f}ms")
    # Verify map loads within acceptable threshold
    assert elapsed < MAX_MAP_LOAD_TIME, \
        f"Map too slow: {elapsed:.0f}ms (threshold: {MAX_MAP_LOAD_TIME}ms)"

def test_page_load_performance(page):
    """TC-06: Verify page DOM loads within performance threshold"""
    # Measure page load time
    start = time.time()
    page.goto("https://maps.roadtrippers.com")
    page.wait_for_load_state("domcontentloaded")
    elapsed = (time.time() - start) * MS_MULTIPLIER

    print(f"\nPage load time: {elapsed:.0f}ms")
    # Verify page loads within acceptable threshold
    assert elapsed < MAX_PAGE_LOAD_TIME, \
        f"Page too slow: {elapsed:.0f}ms (threshold: {MAX_PAGE_LOAD_TIME}ms)"