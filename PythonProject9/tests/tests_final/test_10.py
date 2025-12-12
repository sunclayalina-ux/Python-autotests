import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.base_page import BasePage


@allure.feature("Оформление заказа")
class Test10:
    @pytest.fixture
    def registered_user(self, main_page, auth_page, page):
        """Фикстура для зарегистрированного пользователя"""
        main_page.navigate()
        main_page.go_to_my_account()
        auth_page.go_to_registration()

        username = "test_user_" + generate_random_email().split('@')[0]
        email = generate_random_email()
        password = generate_random_password(20)

        auth_page.register_user(username, email, password)
        return {"username": username, "email": email, "password": password}

    @allure.title("Оформление заказа зарегистрированным пользователем")
    def test_checkout_registered_user(self, main_page, checkout_page, page, registered_user):
        with allure.step("Предусловие: Пользователь авторизован"):
            assert page.is_visible("text=Выйти"), "Пользователь не авторизован"

        with allure.step("Добавить товары в корзину"):
            main_page.hover_pizza_card(0)
            main_page.add_pizza_to_cart(0)

        with allure.step("Перейти в корзину"):
            page.goto("https://pizzeria.skillbox.cc/cart/")

        with allure.step("Нажать 'Перейти к оплате'"):
            page.click("text=Перейти к оплате")

        with allure.step("Заполнить данные для доставки"):
            checkout_page.fill_billing_details(
            "Иван",
            "Петров",
            "ул. Тестовая, д. 1",
            "Москва",
            "+79999999999",
            registered_user["email"]
            )

        with allure.step("Выбрать дату доставки 'завтра'"):
        # Здесь нужно реализовать логику для выбора завтрашней даты
            import datetime
            tomorrow = (datetime.datetime.now() + datetime.timedelta(days=1)).strftime("%d.%m.%Y")
            checkout_page.select_delivery_date(tomorrow)

        with allure.step("Выбрать способ оплаты 'Оплата при доставке'"):
            checkout_page.select_cash_payment()

        with allure.step("Нажать чекбокс условий"):
            checkout_page.accept_terms()

        with allure.step("Подтвердить заказ"):
            checkout_page.place_order()

        with allure.step("Проверить страницу подтверждения заказа"):
            assert checkout_page.is_order_received(), "Не отображается страница подтверждения заказа"
            assert page.is_visible(".order-number"), "Не отображается номер заказа"
