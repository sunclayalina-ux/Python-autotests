import pytest
import allure
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


@allure.feature("Проверка заказа")
class Test11:
    @allure.title("Проверка подтверждения заказа")
    def test_order_confirmation_details(self, main_page, checkout_page, page, registered_user):
        with allure.step("Оформить заказ (используя предыдущий тест)"):
            self.test_checkout_registered_user(main_page, checkout_page, page, registered_user)

        with allure.step("Проверить список товаров, количество и опции"):
            assert page.is_visible(".product-name"), "Не отображается список товаров"

        with allure.step("Проверить общую сумму заказа"):
            assert page.is_visible(".order-total"), "Не отображается общая сумма"

        with allure.step("Проверить данные для доставки и адрес"):
            assert page.is_visible("text=ул. Тестовая"), "Не отображается адрес доставки"

        with allure.step("Проверить контактные данные"):
            assert page.is_visible(f"text={registered_user['email']}"), "Не отображается email"
            assert page.is_visible("text=+79999999999"), "Не отображается телефон"

        with allure.step("Проверить дату и способ оплаты"):
            assert page.is_visible("text=Оплата при доставке"), "Не отображается способ оплаты"