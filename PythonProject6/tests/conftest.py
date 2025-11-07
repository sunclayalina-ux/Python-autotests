import pytest
import logging
from selenium import webdriver
#import utils.logger
import logging.config
from os import path
#from tests.conftest import setup_logger
from utils.logger import setup_logger


#lof_file_path = path.join(path.dirname(path.abspath(__file__)), 'logging.ini')
#logging.config.fileConfig(lof_file_path)
#logger = setup_logger()


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    logger = setup_logger('test_session')
    logger.info("Начало сессии тестов")
    yield
    logger.info("Завершение сессии тестов")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    logger = setup_logger('test_report')
    if report.when == "call":
        if report.failed:
            logger.error(f"Тест {item.name} завершился с ошибкой")
        else:
            logger.info(f"Тест {item.name} выполнен успешно")


def pytest_addoption(parser):
    parser.addini("selenium_url", "Selenium Hub url", default="http://localhost:4444/wd/hub")
    parser.addini("browser_name", "Browser name for tests", default="chrome")
    parser.addini("browser_version", "Browser version for tests", default="latest")
    parser.addini("headless", "Run browser in headless mode", default="False")
