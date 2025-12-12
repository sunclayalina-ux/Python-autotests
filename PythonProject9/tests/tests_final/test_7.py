import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.base_page import BasePage

class Test7:
    @allure.title("7. Удаление товара из корзины")
    def test_remove_item_from_cart(self, main_page, cart_page, page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Добавить товар в корзину"):
            main_page.hover_pizza_card(0)
            main_page.add_pizza_to_cart(0)
            initial_cart_total = main_page.get_cart_total()

        with allure.step("Перейти в корзину"):
            page.goto("https://pizzeria.skillbox.cc/cart/")

        with allure.step("Получить начальную сумму в корзине"):
            cart_initial_total = cart_page.get_cart_total()

        with allure.step("Нажать на кнопку удалить 'Крестик'"):
            cart_page.remove_item_from_cart(0)

        with allure.step("Проверить, что позиция удалена и сумма пересчитана"):
            page.wait_for_load_state("networkidle")
            new_cart_total = cart_page.get_cart_total()
            assert new_cart_total < cart_initial_total, "Сумма не уменьшилась после удаления"

        with allure.step("Проверить обновление счетчика в шапке"):
            page.goto("https://pizzeria.skillbox.cc/")
            new_header_total = main_page.get_cart_total()
            assert new_header_total < initial_cart_total, "Счетчик в шапке не обновился"
