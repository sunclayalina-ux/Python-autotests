import pytest
import time
import allure
import logging
from playwright.sync_api import Page, expect, ElementHandle
import re


logger = logging.getLogger(__name__)


class TestGitHub5:
    def test_chart51(self, go_to_url, wait_element, page: Page):
        go_to_url("https://github.com/microsoft/vscode/graphs/commit-activity")
        """
        Шаги теста 5:
        1. Открыть страницу графика активности коммитов VS Code
        2. Найти элемент графика
        3. Навести курсор на элемент графика
        4. Дождаться появления тултипа
        5. Получить текст тултипа
        """
        page.wait_for_selector(".highcharts-container", state="visible")
        page.wait_for_timeout(2000)

        chart_points = page.locator(".highcharts-series-group .highcharts-point")
        point_count = chart_points.count()

        assert point_count > 0, "Не найдено точек на графике"
        print(f"Найдено точек на графике: {point_count}")

        target_point = chart_points.nth(2)
        target_point.hover(force=True)
        page.wait_for_timeout(2000)

        tooltip = page.locator("div.highcharts-tooltip")
        tooltip_text = tooltip.text_content()
        print(f"Текст тултипа: {tooltip_text}")

        logger.info(f"Тест завершен успешно. Тултип: {tooltip_text}")
        pass
