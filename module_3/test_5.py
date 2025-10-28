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

class TestGitHub2:
    def test_chart2(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://github.com/microsoft/vscode/graphs/commit-activity")
        time.sleep(10)
        #WebDriverWait(driver, 10).until(
        #EC.presence_of_element_located((By.CSS_SELECTOR, ".highcharts-background"))
        #)

        chart_element = driver.find_element(By.XPATH,
        "//*[local-name()='svg']//*[local-name()='g' and contains(@class,'highcharts-series')]//*[local-name()='path'][3]")
        time.sleep(5)
        # WebDriverWait(driver, 10).until(
        # EC.presence_of_element_located((By.XPATH,
        actions = ActionChains(driver)
        actions.move_to_element(chart_element).perform()
        time.sleep(10)
        WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".highcharts-label-box"))
        )
        chart_element_after_hover = driver.find_element(By.XPATH,
        "//*[local-name()='svg']//*[local-name()='g' and contains(@class,'highcharts-series')]//*[local-name()='path'][3]")
        time.sleep(10)
        attributes = chart_element_after_hover.get_property("attributes")
        print("Атрибуты элемента после наведения:")
        for attr in attributes:
            print(f" {attr['name']}: {attr['value']}")
        try:
            tooltip = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".highcharts-tooltip-box"))
            )
            time.sleep(10)
            tooltip_text = tooltip.text
            if not tooltip_text.strip():
                tooltip_text = tooltip.get_attribute('textContent') or tooltip.get_attribute('innerText') or ""

            print(f"Текст тултипа: {tooltip_text}")
        except:
            pass
