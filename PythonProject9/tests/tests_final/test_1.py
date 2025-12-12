import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.base_page import BasePage


@allure.feature("Главная страница")
@allure.story("Добавление пиццы в корзину со слайдера на главной странице")
class Test1:
    @allure.title("Добавление пиццы в корзину со слайдера на главной странице")
    def test_add_pizza_from_slider(self, page: Page, main_page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Навести курсор на любую пиццу в слайдере"):
            main_page.hover_pizza_card(0)

        with allure.step("Убедиться, что появилась кнопка 'В корзину'"):
            assert main_page.is_add_to_cart_visible(0), "Кнопка 'В корзину' не отображается"

        with allure.step("Получить начальную сумму корзины"):
            initial_total = main_page.get_cart_total()

        with allure.step("Нажать кнопку 'В корзину'"):
            main_page.add_pizza_to_cart(0)

        with allure.step("Проверить, что сумма корзины увеличилась на стоимость добавленной пиццы"):
            new_total = main_page.get_cart_total()
            assert new_total > initial_total, f"Сумма корзины не увеличилась: {new_total} <= {initial_total}"
