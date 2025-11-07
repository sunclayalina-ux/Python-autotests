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


class TestGitHub:
    def test_chart(self, selenium):
        selenium.get("https://github.com/microsoft/vscode/graphs/commit-activity")
        time.sleep(5)
        chart_element = selenium.find_element(By.CSS_SELECTOR, 'path[aria-label*="250"]')
        actions = ActionChains(selenium)
        actions.move_to_element(chart_element).perform()
        time.sleep(5)
        pass
