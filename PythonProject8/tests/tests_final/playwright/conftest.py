import pytest
import allure
import logging
from utils.network_helpers import setup_driver_for_interception
#import argparse

@pytest.fixture
def playwright_browser_context_args(playwright_browser_context_args):
    return {
    **playwright_browser_context_args,
    "viewport": {"width": 1920, "height": 1080},
    "ignore_https_errors": True,
    }

@pytest.fixture
def browser_type_launch_args(browser_type_launch_args):
    return {
    **browser_type_launch_args,
    "headless": False,
    "slow_mo": 100,
    }


@pytest.fixture
def enable_network_intercept(request):
    return request.config.getoption("--enable-network-intercept")


@pytest.fixture
def selenium(page):
    class PlaywrightSeleniumWrapper:
        def __init__(self, page):
            self.page = page
            self.get = page.goto
            self.find_element = page.locator
    return PlaywrightSeleniumWrapper(page)


@pytest.fixture
def logged_in_page(page, base_url):
    page.goto(f"{base_url}/login")
    page.fill("#username", "testuser")
    page.fill("#password", "testpass")
    page.click("#login-button")
    return page
