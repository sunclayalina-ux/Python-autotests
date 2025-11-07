pytest_plugins = [
    "src.fixtures"
]

import pytest
import logging
from selenium import webdriver
#import utils.logger


def setup_logger(param):
    pass


@pytest.fixture(scope="function")
def browser():
    logger = setup_logger('browser')
    logger.info("Запуск браузера")
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
    logger.info("Браузер закрыт")


def pytest_addoption(parser):
    parser.addini("selenium_url", "Selenium Hub url")
    parser.addini("browser_name", "Browser name for tests")
    parser.addini("browser_version", "Browser version for tests")
    parser.addini("headless", "Run browser in headless mode")