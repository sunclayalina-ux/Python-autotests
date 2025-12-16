import pytest
from playwright.sync_api import Browser, Page
#import allure
#import logging
#from utils.network_helpers import setup_driver_for_interception
#import argparse


@pytest.fixture(scope="function")
def playwright_page(browser: Browser) -> Page:
    context = browser.new_context(
    viewport={"width": 1920, "height": 1080},
    ignore_https_errors=True
    )
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="session")
def browser(playwright):
    browser = playwright.chromium.launch(headless=False)
    yield browser
    browser.close()
