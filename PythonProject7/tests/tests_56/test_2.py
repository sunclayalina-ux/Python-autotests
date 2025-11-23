import pytest
import time
import allure
import logging
from playwright.sync_api import Page, expect
import re
from pytest_playwright.pytest_playwright import browser

logger = logging.getLogger(__name__)


class TestAuthor2:
    def test_by_author2(self, go_to_url, wait_element, page: Page):
        go_to_url("https://github.com/microsoft/vscode/issues")
        """
        Шаги теста 2:
        1. Открыть страницу issues репозитория VS Code
        2. Открыть фильтр по автору
        3. Ввести имя автора 'bpasero'
        4. Выбрать автора из выпадающего списка
        5. Дождаться применения фильтра
        6. Проверить, что автор присутствует в поле поиска
        7. Проверить наличие меток автора на странице
        """
        page.get_by_role("button", name="Author").click()
        page.get_by_label("Filter authors").fill("bpasero")
        page.wait_for_timeout(5000)
        page.wait_for_selector('#repository-input')
        page.wait_for_timeout(5000)
        page.locator('//span[contains(text(),"bpasero")]').first.click()
        page.wait_for_timeout(2000)

        search_input = page.locator('#repository-input')
        search_value = search_input.get_attribute('value')
        assert 'bpasero' in search_value, f"Автор не найден в поле поиска. Текущее значение: {search_value}"
        author_indicators = page.locator("[data-testid*='author'], .author-label, [class*='author']")
        author_count = author_indicators.count()
        print(f"Найдено меток автора на странице: {author_count}")
        logger.info(f"Найдено меток автора на странице: {author_count}")
        expect(author_indicators.first).to_be_visible()
        pass
