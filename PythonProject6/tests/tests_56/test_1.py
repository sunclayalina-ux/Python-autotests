import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import allure
import logging


logger = logging.getLogger(__name__)


@allure.suite("Тестирование поиска задач на GitHub")
class TestIssuesSearch:
    @allure.title("Проверка поиска задач с 'bug' в заголовке")
    def test_search_title(self, selenium):
        with allure.step("Открытие страницы issues репозитория VS Code"):
            selenium.get("https://github.com/microsoft/vscode/issues")

        with allure.step("Поиск поля ввода"):
            search_field = selenium.find_element(By.XPATH, '//*[@id="repository-input"]')
            search_field.click()
            action_chains = ActionChains(selenium)
            action_chains.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

        with allure.step("Ввод поискового запроса 'in:title bug'"):
            search_field.send_keys('in:title bug')
            search_field.send_keys(Keys.ENTER)

        with allure.step("Ожидание загрузки результатов"):
            wait = WebDriverWait(selenium, 10)
            wait.until(EC.presence_of_element_located((By.XPATH,
            "//div[@class='ListItems-module__listContainer--sgptj']")))

        with allure.step("Поиск заголовков issues с 'bug'"):
            issue_titles = selenium.find_elements(
            By.XPATH,
            "//a[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'bug')]"
            )

        with allure.step("Проверка результатов"):
            assert len(issue_titles) > 0, "Не найдено ни одной задачи с 'bug' в названии"
            for title_element in issue_titles:
                title_text = title_element.text
                assert "bug" in title_text.lower(), f"Заголовок '{title_text}' не содержит слово 'bug'"
        print(f"Успешно проверено {len(issue_titles)} задач, все содержат 'bug' в названии")
