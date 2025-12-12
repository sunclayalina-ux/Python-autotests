import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage

class Test15:
    @allure.title("Проверка одноразовости промокода")
    def test_coupon_single_use(self, main_page, auth_page, checkout_page, page):
        with allure.step("Зарегистрировать нового пользователя"):
            self.test_register_new_user(main_page, auth_page, page)

        with allure.step("Заполнить корзину любыми товарами"):
            main_page.hover_pizza_card(0)
            main_page.add_pizza_to_cart(0)

        with allure.step("Перейти к оформлению заказа"):
            page.goto("https://pizzeria.skillbox.cc/checkout/")

        with allure.step("Применить промокод GIVEMEHALYAVA"):
            initial_total = checkout_page.get_order_total()
            checkout_page.apply_coupon("GIVEMEHALYAVA")
            page.wait_for_timeout(2000)

        with allure.step("Проверить применение скидки 10%"):
            if checkout_page.is_coupon_applied():
                new_total = checkout_page.get_order_total()
                expected_total = initial_total * 0.9
                assert abs(new_total - expected_total) < 1, f"Скидка не 10%: {new_total} vs {expected_total}"

        with allure.step("Оформить заказ с промокодом"):
            checkout_page.fill_billing_details(
            "Иван", "Петров", "ул. Тестовая", "Москва", "+79999999999", "test@test.com"
            )
            checkout_page.select_cash_payment()
            checkout_page.accept_terms()
            checkout_page.place_order()

        with allure.step("Попробовать использовать тот же промокод повторно"):
        # Добавляем товары в корзину для второго заказа
            page.goto("https://pizzeria.skillbox.cc/")
            main_page.hover_pizza_card(1)
            main_page.add_pizza_to_cart(1)

        # Переходим к оформлению
            page.goto("https://pizzeria.skillbox.cc/checkout/")
            checkout_page.apply_coupon("GIVEMEHALYAVA")

        # Проверяем сообщение о повторном использовании
            assert page.is_visible("text=Этот промокод уже был использован"), "Не появилось сообщение о повторном использовании"