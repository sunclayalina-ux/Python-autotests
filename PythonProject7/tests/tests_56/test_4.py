import pytest
import time
import allure
import logging
from playwright.sync_api import Page, expect
import re


logger = logging.getLogger(__name__)


class TestSkillbox4:
    def test_filter_skillbox4(self, go_to_url, wait_element, page: Page):
        go_to_url("https://skillbox.ru/code/")
        page.wait_for_timeout(2000)
        """
        Шаги теста 4:
        1. Открыть страницу курсов Skillbox
        2. Выбрать тип курса "Профессия"
        3. Настроить диапазон с помощью слайдеров
        4. Выбрать технологию "1С"
        5. Проверить, что отображаются ожидаемые курсы
        6. Убедиться, что все курсы содержат ключевые слова
        """
        wait_element("label[value='profession'] span[class='ui-radio-field__value']").click()
        page.wait_for_timeout(2000)
        page.locator('(//button[@class="ui-range__dot"])[1]').hover()
        page.mouse.down()
        page.mouse.move(x=150, y=0)
        page.mouse.up()
        page.locator('(//button[@class="ui-range__dot"])[2]').hover()
        page.mouse.down()
        page.mouse.move(x=230, y=0)
        page.mouse.up()

        wait_element("//span[@class='filter-checkboxes-list__value'][contains(text(),'1С')]").click()
        page.wait_for_timeout(2000)
        self.verify_expected_courses()

    def verify_expected_courses(self, page: Page):
        expected_courses = ["1С", "Программист"]

        course_cards = page.locator("article div a").first

        found_courses = []
        for card in course_cards:
            course_name = card.text.strip()
            found_courses.append(course_name)
            print(f"Найден курс: {course_name}")
        assert len(found_courses) > 0, "Не найдено ни одного курса"
        missing_courses = []
        for expected_course in expected_courses:
            found = False
            for found_course in found_courses:
                if expected_course.lower() in found_course.lower():
                    found = True
                    break
            if not found:
                missing_courses.append(expected_course)

        assert len(missing_courses) == 0, (
            f"Не найдены курсы: {missing_courses}\n"
            f"Найденные курсы: {found_courses}"
        )

        print(f"✓ Проверка пройдена!")
        print(f"✓ Всего найдено курсов: {len(found_courses)}")
        pass
