import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def set_up_browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

class TestIssuesSearch:
    def test_search_title(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://github.com/microsoft/vscode/issues")
        search_field = driver.find_element(By.XPATH, '//*[@id="repository-input"]')
        search_field.click()
        action_chains = ActionChains(driver)
        action_chains.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        search_field.send_keys('in:title bug')
        search_field.send_keys(Keys.ENTER)
        time.sleep(5)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='ListItems-module__listContainer--sgptj']")))
        issue_titles = driver.find_elements(
        By.XPATH,
        "//a[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'bug')]"
        )
        assert len(issue_titles) > 0, "Не найдено ни одной задачи с 'bug' в названии"
        for title_element in issue_titles:
            title_text = title_element.text

            assert "bug" in title_text.lower(), f"Заголовок '{title_text}' не содержит слово 'bug'"

        print(f"Успешно проверено {len(issue_titles)} задач, все содержат 'bug' в названии")
        pass
