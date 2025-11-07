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


class Testfiltersearch:
    def test_filters_search(self, selenium):
        selenium.get("https://github.com/search/advanced")
        selenium.find_element(By.ID, 'search_language').send_keys('Python')
        selenium.find_element(By.ID, 'search_stars').send_keys('>20000')
        selenium.find_element(By.ID, 'search_filename').send_keys('environment.yml')
        selenium.find_element(By.XPATH, '//button[contains(text(), "Search")]').click()
        time.sleep(10)
        pass
