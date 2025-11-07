import pytest
import logging
from requests import options
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver import Remote
from selenium.webdriver.chrome.options import Options


@pytest.fixture()
def selenium(pytestconfig):
    options = Options()
    browser_name = pytestconfig.getini("browser_name"),
    logging.info(f'Prepare {browser_name}')
    if pytestconfig.getini("headless") == 'True' and browser_name == "chrome":
        options.add_argument("--headless")
    driver = Remote(
    #selenium = Remote(
        command_executor=pytestconfig.getini("selenium_url"),
        options=options
    )
    options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
    options.add_argument('--start-maximized')
    logging.info(f'Browser {browser_name} has been started.')
    #driver = webdriver.Chrome(options=options)
    #driver.implicitly_wait(30)
    yield driver
    driver.quit()


#@pytest.fixture()
#def selenium():
    #selenium = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    #selenium.maximize_window()
    #yield selenium
    #selenium.quit()





