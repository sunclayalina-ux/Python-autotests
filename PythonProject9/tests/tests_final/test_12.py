import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


@allure.feature("Промокоды")
class TestCoupons:
    @pytest.fixture
    def auth_user_with_cart(self, main_page, auth_page, page):
        #"""Фикстура для авторизованного пользователя с заполненной корзиной"""
        # Регистрируем и авторизуем пользователя
        main_page.navigate()
        main_page.go_to_my_account()
        auth_page.go_to_registration()

        username = "test_user_" + generate_random_email().split('@')[0]
        email = generate_random_email()
        password = generate_random_password(20)

        auth_page.register_user(username, email, password)

        main_page.hover_pizza_card(0)
        main_page.add_pizza_to_cart(0)

        return {"username": username, "email": email, "password": password}

    @allure.title("12. Успешное применение валидного промокода")
    def test_valid_coupon_application(self, checkout_page, page, auth_user_with_cart):
        with allure.step("Предусловие: Корзина не пуста, пользователь авторизован"):
            page.goto("https://pizzeria.skillbox.cc/checkout/")

        with allure.step("Получить исходную сумму заказа"):
            initial_total = checkout_page.get_order_total()

        with allure.step("Нажать на надпись 'Есть купон? Нажмите для ввода купона'"):
            checkout_page.apply_coupon("") # Просто открываем поле

        with allure.step("Ввести промокод GIVEMEHALYAVA"):
            page.fill("#coupon_code", "GIVEMEHALYAVA")

        with allure.step("Нажать кнопку 'Применить купон'"):
            page.click("button[name='apply_coupon']")
            page.wait_for_timeout(3000) # Ждем применения

        with allure.step("Проверить сообщение об успешном применении"):
            assert page.is_visible("text=Промокод успешно применен"), "Не появилось сообщение об успешном применении"

        with allure.step("Проверить применение скидки 10%"):
            if page.is_visible(".cart-discount"):
                new_total = checkout_page.get_order_total()
                expected_total = initial_total * 0.9
                assert abs(new_total - expected_total) < 1, f"Скидка не 10%: {new_total} vs {expected_total}"
