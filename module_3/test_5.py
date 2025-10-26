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
        global saved_tooltip_data
        driver = set_up_browser
        driver.get("https://github.com/microsoft/vscode/graphs/commit-activity")
        time.sleep(5)
        chart_element = driver.find_element(By.XPATH, "//div//*[name()='g' and contains(@class,'highcharts')]//*[name()='g' and contains(@class,'highcharts')]//*[name()='path'][3]")
        actions = ActionChains(driver)
        actions.move_to_element(chart_element).perform()
        time.sleep(5)
        try:
            tooltip_selectors = [
            (By.XPATH, "//*[contains(@class, 'highcharts-tooltip-box')]")
            ]
            tooltip = None
            for by, selector in tooltip_selectors:
                try:
                    tooltip = WebDriverWait(driver, 5).until(
                    EC.visibility_of_element_located((by, selector))
                    )
                    if tooltip.is_displayed():
                        print(f"Тултип найден через селектор: {selector}")
                        break
                except:
                    continue
            if tooltip:
                tooltip_text = tooltip.text
                if not tooltip_text.strip():
                    tooltip_text = tooltip.get_attribute('textContent') or tooltip.get_attribute('innerText') or ""
                print(f"Текст тултипа: '{tooltip_text}'")
        except:
                pass