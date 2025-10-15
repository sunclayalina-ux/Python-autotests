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

class TestInput:
    def test_search_issues_by_title(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://github.com/microsoft/vscode/issues")
        search_field = driver.find_element(By.XPATH, '//*[@id="repository-input"]')
        search_field.click()
        action_chains = ActionChains(driver)
        action_chains.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        search_field.send_keys('in:title bug')
        search_field.send_keys(Keys.ENTER)
        time.sleep(10)
        pass



