import allure
import pytest
import logging
import logging.config
from utils.logger import setup_logger
from playwright.sync_api import Browser
from typing import Generator
from playwright.sync_api import sync_playwright
from pages.main_page import MainPage
#from pages.cart_page import CartPage
#from pages.pizza_page import PizzaPage
from pages.auth_page import AuthPage
from pages.menu_page import MenuPage
from pages.checkout_page import CheckoutPage
from pages.bonus_page import BonusPage
import os
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    logger = setup_logger('test_session')
    logger.info("Начало теста")
    yield
    logger.info("Завершение теста")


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



@pytest.fixture(scope="session")
class Browser:
    def browser(self):
        logger = setup_logger("browser_fixture")
        with sync_playwright() as p:
            logger.info("Открытие браузера")
        # Для отладки можно использовать headless=False
        browser = p.chromium.launch(headless=os.getenv('HEADLESS', 'false').lower() == 'false')
        yield browser
        logger.info("Закрытие браузера")
        browser.close()

@pytest.fixture
class Page:
    def page(browser):
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(30000)
        yield page
        context.close()

@pytest.fixture
class MainPage:
    def main_page(page: Page):
        return MainPage(page)


@pytest.fixture
class CartPage:
    def cart_page(page: Page):
        return CartPage(page)

@pytest.fixture
class PizzaPage:
    def pizza_page(page: Page):
        return PizzaPage(page)

@pytest.fixture
class AuthPage:
    def auth_page(page):
        return AuthPage(page)

@pytest.fixture
class MenuPage:
    def menu_page(page: Page):
        return MenuPage(page)

@pytest.fixture
class CheckoutPage:
    def checkout_page(page):
        return CheckoutPage(page)

@pytest.fixture
class BonusPage:
    def bonus_page(page):
        return BonusPage(page)

