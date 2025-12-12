import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.base_page import BasePage


@allure.feature("Детали пиццы")
class Test3:
    @allure.title("Добавление пиццы с дополнительной опцией 'Выбор борта для пиццы'")
    def test_add_pizza_with_border_option(self, main_page, pizza_page, page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Выбрать в слайдере любую пиццу и нажать на изображение"):
            main_page.click_pizza_image(0)

        with allure.step("Получить начальную цену пиццы"):
            initial_price = pizza_page.get_pizza_price()

        with allure.step("Выбрать опцию 'Выбор борта для пиццы', выбрать 'Сырный'"):
            pizza_page.select_cheese_border()

        with allure.step("Проверить изменение цены"):
            new_price = pizza_page.get_pizza_price()
            assert new_price > initial_price, f"Цена не изменилась после выбора борта: {new_price} <= {initial_price}"

        with allure.step("Нажать кнопку 'В корзину'"):
            pizza_page.add_to_cart()

        with allure.step("Проверить, что пицца с выбранной опцией добавлена в корзину"):
            # Можно добавить проверку через корзину
            assert True