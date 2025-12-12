import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.base_page import BasePage

@allure.feature("Корзина")
class Test5:
    @allure.title("Просмотр и редактирование корзины")
    def test_view_and_edit_cart(self, main_page, cart_page, page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Добавить несколько пицц в корзину"):
            main_page.hover_pizza_card(0)
            main_page.add_pizza_to_cart(0)
            main_page.hover_pizza_card(1)
            main_page.add_pizza_to_cart(1)

        with allure.step("Перейти в корзину"):
            page.goto("https://pizzeria.skillbox.cc/cart/")

        with allure.step("Проверить наличие всех добавленных пицц, их количество и выбранные опции"):
            items_count = cart_page.get_items_count()
            assert items_count >= 2, f"В корзине меньше 2 товаров: {items_count}"

        with allure.step("Увеличить количество для одной из позиций"):
            initial_total = cart_page.get_cart_total()
            cart_page.increase_quantity(0)

        with allure.step("Нажать кнопку 'Обновить корзину'"):
            cart_page.update_cart()

        with allure.step("Проверить пересчет суммы заказа"):
            new_total = cart_page.get_cart_total()
            assert new_total > initial_total, f"Сумма не изменилась после увеличения количества: {new_total} <= {initial_total}"
