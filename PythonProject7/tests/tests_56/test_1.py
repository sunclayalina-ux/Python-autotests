import pytest
import allure
import logging
from playwright.sync_api import Page, expect
import time
import re


logger = logging.getLogger(__name__)


@allure.suite("Тестирование поиска задач на GitHub")
class TestIssuesSearch1:
    @allure.title("Проверка поиска задач с 'bug' в заголовке")
    def test_search_title1(self, go_to_url, wait_element, page: Page, bug=None):
        with allure.step("Открытие страницы issues репозитория VS Code"):
            go_to_url("https://github.com/microsoft/vscode/issues")
            page.wait_for_timeout(2000)

        with allure.step("Поиск и заполнение поля ввода"):
            search_field = page.locator('#repository-input')
            search_field.click()
            search_field.fill('in:title bug')
            search_field.press('Enter')
            page.wait_for_timeout(2000)

        with allure.step("Ожидание загрузки результатов"):
            page.wait_for_selector("//div[@class='ListItems-module__listContainer--sgptj']")
            page.wait_for_timeout(2000)

        with allure.step("Поиск заголовков issues с 'bug'"):
            issue_titles = page.locator('.IssuePullRequestTitle-module__ListItemTitle_1--FWLq8').all_text_contents()
            assert len(issue_titles) > 0, "Не найдено ни одной задачи"

            valid_count = 0
            for title in issue_titles:
                if "bug" in title.lower():
                    valid_count += 1
                else:
                    pytest.fail(f"Заголовок '{title}' не содержит слово 'bug'")

            print(f"Успешно проверено {valid_count} задач, все содержат 'bug' в названии")
            logger.info(f"Успешно проверено {valid_count} задач, все содержат 'bug' в названии")
            pass
