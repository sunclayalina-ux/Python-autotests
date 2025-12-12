import pytest
import allure
import logging
import logging.config
from os import path
from utils.logger import setup_logger
import os
import time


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
    parser.addoption("--selenium_url", help="Selenium Hub url", default="http://localhost:4444/wd/hub")
    parser.addoption("--browser_name", action="store", help="Browser name for tests", default="chrome")
    parser.addoption("--browser_version", help="Browser version for tests", default="latest")
    parser.addoption("--selenium-browser", action="store", default="chrome", help="Browser for Selenium tests: chrome")
    parser.addoption("--headless", action="store_true", default=False, help="Run in headless mode")
    parser.addoption("--base-url", action="store", default="https://pizzeria.skillbox.cc", help="Base URL")
    parser.addoption("--enable-network-intercept", action="store_true", default=False,
    help="Enable network request interception")


@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--base-url", default="https://pizzeria.skillbox.cc")


@pytest.fixture(autouse=True)
def log_test_start(request):
    logger = setup_logger("test_logger")
    logger.info(f"Начало теста: {request.node.name}")
    yield
    logger.info(f"Завершение теста: {request.node.name}")


def pytest_configure(config):
    config.addinivalue_line(
    "markers",
    "playwright: mark test as playwright test"
    )
    config.addinivalue_line(
    "markers",
    "selenium: mark test as selenium test"
    )


def pytest_configure(config):
    config.addinivalue_line("markers", "playwright: mark test as playwright test")
    config.addinivalue_line("markers", "selenium: mark test as selenium test")
    config.addinivalue_line("markers", "network: test with network interception")


def pytest_collection_modifyitems(items, config):
    for item in items:
        if "playwright" in str(item.fspath).lower():
            item.add_marker(pytest.mark.playwright)
        elif "selenium" in str(item.fspath).lower():
            item.add_marker(pytest.mark.selenium)
