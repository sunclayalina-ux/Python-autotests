import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

@pytest.fixture
def set_up_browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

class Testfiltersearch:
    def test_filters_search(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://github.com/search/advanced")
        driver.find_element(By.ID, 'search_language').send_keys('Python')
        driver.find_element(By.ID, 'search_stars').send_keys('>20000')
        driver.find_element(By.ID, 'search_filename').send_keys('environment.yml')
        driver.find_element(By.XPATH, '//button[contains(text(), "Search")]').click()
        time.sleep(10)
        pass


