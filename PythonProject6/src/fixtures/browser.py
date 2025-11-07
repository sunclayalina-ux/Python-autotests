import pytest
import logging
#from requests import options
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver import Remote
from selenium.webdriver.chrome.options import Options
from utils.logger import setup_logger


@pytest.fixture()
def selenium(pytestconfig):
    logger = setup_logger('selenium_fixture')
    browser_name = pytestconfig.getini("browser_name")
    selenium_url = pytestconfig.getini("selenium_url")
    headless = pytestconfig.getini("headless")
    logger.info(f'Подготовка браузера {browser_name}')
    if browser_name == "chrome":
        options = Options()
        if headless == 'True':
            options.add_argument("--headless")
            options.add_argument('--start-maximized')
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-extensions")
            options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
            logger.info(f'Запуск браузера {browser_name} через Selenium Grid')
            driver = Remote(
            command_executor=selenium_url,
            options=options
            )
    logger.info(f'Браузер {browser_name} успешно запущен')
    yield driver
    logger.info("Завершение работы браузера")
    driver.quit()
