import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.base_page import BasePage

class Test6:
    @allure.title("Изменение количества товара в корзине")
    def test_change_product_quantity(self, main_page, cart_page, page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Добавить пиццу в корзину"):
            main_page.hover_pizza_card(0)
            main_page.add_pizza_to_cart(0)

        with allure.step("Перейти в корзину"):
            page.goto("https://pizzeria.skillbox.cc/cart/")

        with allure.step("Нажать дважды на стрелку 'Вверх' для увеличения количества"):
            initial_total = cart_page.get_cart_total()
            cart_page.increase_quantity(0, times=2)

        with allure.step("Проверить, что общая стоимость не меняется до обновления"):
            current_total = cart_page.get_cart_total()
            assert current_total == initial_total, "Сумма изменилась до обновления корзины"

        with allure.step("Нажать кнопку 'Обновить корзину'"):
            cart_page.update_cart()

        with allure.step("Проверить пересчет суммы"):
            new_total = cart_page.get_cart_total()
            assert new_total > initial_total, f"Сумма не увеличилась после обновления: {new_total} <= {initial_total}"