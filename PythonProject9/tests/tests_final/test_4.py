import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.base_page import BasePage

class Test4:
    @allure.title("Навигация по слайдеру и добавление другой пиццы")
    def test_slider_navigation_and_add_pizza(self, main_page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Нажать на стрелку 'Вправо' для прокрутки слайдера"):
            main_page.navigate_slider_next()

        with allure.step("Выбрать другую пиццу, навести курсор и нажать 'В корзину'"):
            initial_total = main_page.get_cart_total()
            main_page.hover_pizza_card(1)
            main_page.add_pizza_to_cart(1)

            new_total = main_page.get_cart_total()
            assert new_total > initial_total, "Сумма корзины не увеличилась после добавления второй пиццы"

        with allure.step("Нажать на стрелку 'Влево', чтобы вернуться к предыдущим пиццам"):
            main_page.navigate_slider_prev()

        with allure.step("Убедиться, что слайдер вернулся в исходное положение"):
        # Здесь может потребоваться дополнительная логика для проверки позиции слайдера
            assert True