import document
import pytest
from selenium import webdriver
from selenium.webdriver.common import action_chains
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


class TestSkillbox:
    def test_filter_skillbox(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://skillbox.ru/code/")
        driver.find_element(By.XPATH, "//label[contains(., 'Профессия')]").click()
        left_slider = driver.find_element(By.XPATH, "(//div[@role='slider'])[1]")
        actions = ActionChains(driver)
        actions.drag_and_drop_by_offset(left_slider, 100, 0).perform()
        right_slider = driver.find_element(By.XPATH, "(//div[@role='slider'])[2]")
        actions = ActionChains(driver)
        actions.drag_and_drop_by_offset(right_slider, xoffset=-66, yoffset=0).perform()
        action_chains.release()
        time.sleep(5)
        driver.find_element(By.XPATH, "//span[@class='filter-checkboxes-list__value'][contains(text(),'1С')]").click()
        time.sleep(10)
        pass