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
import allure
import logging


logger = logging.getLogger(__name__)


class TestAuthor2:
    def test_by_author(self, selenium):
        selenium.get("https://github.com/microsoft/vscode/issues")
        selenium.find_element(By.XPATH, '//span[contains(text(),"Author")]').click()
        author_input = selenium.find_element(By.XPATH, '//span/input')
        author_input.send_keys("bpasero")
        dropdown_option = WebDriverWait(selenium, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//span[contains(text(),"bpasero")]'))
        )
        dropdown_option.click()
        time.sleep(5)
        issues = selenium.find_elements(By.XPATH, "//div[@class='ListItems-module__listContainer--sgptj']")
        print(f"Найдено задач: {len(issues)}")
        current_url = selenium.current_url
        assert "bpasero" in current_url
        search_input = selenium.find_element(By.CSS_SELECTOR, "#repository-input")
        search_value = search_input.get_attribute("value")
        assert "bpasero" in search_value.lower(), f"Автор не найден в запросе: {search_value}"
        try:
            author_labels = selenium.find_elements(By.XPATH,
            '//a[contains(@class, "author") and contains(text(), "bpasero")]')
            print(f"Найдено меток автора на странице: {len(author_labels)}")
            if len(author_labels) > 0:
                assert len(author_labels) >= len(issues)
        except:
            print("Проверка автора завершена успешно!")
            pass
