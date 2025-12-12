import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from pages.main_page import MainPage
from pages.cart_page import CartPage
from pages.pizza_page import PizzaPage
from pages.reg_page import RegPage
from pages.menu_page import MenuPage
from pages.checkout_page import CheckoutPage
from pages.confirm_page import ConfirmPage
from pages.bonus_page import BonusPage
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options
import logging
import allure
import time
from selenium.webdriver.support.ui import WebDriverWait
from utils.logger import setup_logger


logger = logging.getLogger(__name__)


@pytest.fixture(scope="function")
def selenium_driver(request):
    browser_name = request.config.getoption("--selenium-browser")
    logger = setup_logger("browser_fixture")
    headless = request.config.getoption("--headless")
    driver = None

    try:
        if browser_name == "chrome":
            from selenium.webdriver.chrome.options import Options as ChromeOptions
            options = ChromeOptions()

            if headless:
                options.add_argument("--headless")
                options.add_argument("--start-maximized")
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-dev-shm-usage")
                options.add_argument("--disable-notifications")
                options.add_argument("--disable-popup-blocking")
                options.add_argument("--disable-gpu")
                options.add_argument("--disable-extensions")
                options.add_experimental_option("excludeSwitches", ["enable-logging"])

            service = ChromeService(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            # driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)

        elif browser_name == "firefox":
            from selenium.webdriver.firefox.options import Options as FirefoxOptions
            options = FirefoxOptions()

            if headless:
                options.add_argument("--headless")

            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=options)

        else:
            raise ValueError(f"Unsupported browser: {browser_name}")

        logger.info(f"Браузер {browser_name} запущен (headless={headless})")
        driver.implicitly_wait(10)
        driver.set_page_load_timeout(30)
        driver.maximize_window()

        yield driver

    except Exception as e:
        logger.error(f"Ошибка при запуске браузера: {e}")
        raise

    finally:
        logger.info("Закрытие браузера")
        if driver:
            driver.quit()


@pytest.fixture
def main_page(selenium_driver, base_url):
    page = MainPage(selenium_driver)
    page.base_url = base_url
    page.open()
    return page

@pytest.fixture
def cart_page(selenium_driver, base_url):
    page = CartPage(selenium_driver)
    page.base_url = base_url
    return page

@pytest.fixture
def pizza_page(selenium_driver, base_url):
    page = PizzaPage(selenium_driver)
    page.base_url = base_url
    return page

@pytest.fixture
def reg_page(selenium_driver, base_url):
    page = RegPage(selenium_driver)
    page.base_url = base_url
    return page

@pytest.fixture
def menu_page(selenium_driver, base_url):
    page = MenuPage(selenium_driver)
    page.base_url = base_url
    return page

@pytest.fixture
def checkout_page(selenium_driver, base_url):
    page = CheckoutPage(selenium_driver)
    page.base_url = base_url
    return page

@pytest.fixture
def confirm_page(selenium_driver, base_url):
    page = ConfirmPage(selenium_driver)
    page.base_url = base_url
    return page

@pytest.fixture
def bonus_page(selenium_driver, base_url):
    page = BonusPage(selenium_driver)
    page.base_url = base_url
    return page

@pytest.fixture(scope="function")
def remote_driver(request):
    selenium_url = request.config.getoption("--selenium_url")
    browser_name = request.config.getoption("--selenium-browser")
    browser_version = request.config.getoption("--browser_version")
    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    options.set_capability("browserVersion", browser_version)

    driver = webdriver.Remote(
    command_executor=selenium_url,
    options=options
    )
    yield driver
    if driver:
        driver.quit()
