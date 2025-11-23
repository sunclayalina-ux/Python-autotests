import allure
import pytest
import logging
import logging.config
from os import path
from utils.logger import setup_logger
from playwright.sync_api import Page, Browser
from typing import Generator


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    logger = setup_logger('test_session')
    logger.info("Начало теста")
    yield
    logger.info("Завершение теста")


@pytest.fixture(scope="function")
def page(browser: Browser) -> Generator[Page, None, None]:
    context = browser.new_context(
    viewport={'width': 1920, 'height': 1080},
    ignore_https_errors=True
    )
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture
def go_to_url(page: Page):
    @allure.step('Открытие страницы {url}')
    def _go_to_url(url: str):
        page.goto(url, wait_until='domcontentloaded')
    return _go_to_url


@pytest.fixture
def wait_element(page: Page):
    @allure.step('Ожидание элемента со значением {value}')
    def _wait_element(selector: str, timeout: int = 30000):
        return page.wait_for_selector(selector, timeout=timeout)
    return _wait_element
