import pytest
from playwright.sync_api import Page, expect
from pages.landing_page import LandingPage

@pytest.fixture
def landing(page):
    lp = LandingPage(page)
    lp.open()
    return lp