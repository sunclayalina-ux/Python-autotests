import pytest
import logging.config
from os import path
from selenium import webdriver
from tests.conftest import setup_logger
#import utils.logger import setup_logger

lof_file_path = path.join(path.dirname(path.abspath(__file__)), 'logging.ini')
logging.config.fileConfig(lof_file_path)
logger = setup_logger()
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

