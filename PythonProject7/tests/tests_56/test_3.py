import pytest
import time
import allure
import logging
import re
from playwright.sync_api import Page, expect


logger = logging.getLogger(__name__)


class Testfiltersearch3:
    def test_filters_search3(self, go_to_url, wait_element, page: Page):
        go_to_url("https://github.com/search/advanced")
        """
        Шаги теста 3:
        1. Открыть страницу расширенного поиска GitHub
        2. Заполнить поле языка программирования: Python
        3. Заполнить поле количества звезд: >20000
        4. Заполнить поле имени файла: environment.yml
        5. Выполнить поиск
        6. Дождаться загрузки результатов
        7. Проверить каждый репозиторий на соответствие критериям
        8. Убедиться что у всех репозиториев >20000 звезд
        """
        page.wait_for_timeout(2000)
        page.get_by_label('Written in this language').select_option('Python')
        page.get_by_label('With this many stars').fill('>20000')
        page.get_by_label('With this file name').fill('environment.yml')
        page.locator("div[class ='d-flex d-md-block'] button[type='submit']").click()
        page.wait_for_timeout(2000)

        repos = page.locator('//div[@class="Box-sc-62in7e-0 gwXVXe"]/div')
        repos_count = repos.count()
        print(f"Найдено репозиториев: {repos_count}")
        for i in range(repos_count):
            repo = repos.nth(i)
            name_element = repo.locator('//h3[1]/div[contains (@class, text-normal)]').first
            name = name_element.text_content().strip()
            stars_element = repo.locator('//a[contains(@href, "stargazers")]').first
            if stars_element.is_visible():
                stars_text = stars_element.text_content().strip()

                if 'k' in stars_text:
                    stars = int(float(stars_text.replace('k', '').replace(',', '.')) * 1000)
                else:
                    stars = int(stars_text.replace(',', ''))
                print(f"{name}: {stars} звезд")

                assert stars > 20000, f"Репозиторий '{name}' имеет только {stars} звезд"
            else:
                pytest.fail(f"Не удалось найти количество звезд для репозитория '{name}'")
                pass
