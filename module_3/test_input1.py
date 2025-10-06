import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time



class TestInput:
    def test_search_issues_by_title(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://github.com/microsoft/vscode/issues")
        el = driver.find_element(By.CLASS_NAME, "repository-label")
        el.clear()
        el.send_keys("in:title bug", Keys.ENTER)
        pass









