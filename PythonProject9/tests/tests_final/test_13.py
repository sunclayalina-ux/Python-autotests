import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


@allure.title("13. Попытка применения невалидного промокода")
def test_invalid_coupon_application(self, checkout_page, page, auth_user_with_cart):
with allure.step("Предусловие: Корзина не пуста, пользователь авторизован"):
page.goto("https://pizzeria.skillbox.cc/checkout/")

with allure.step("Получить исходную сумму заказа"):
initial_total = checkout_page.get_order_total()

with allure.step("Открыть поле для ввода промокода"):
checkout_page.apply_coupon("")

with allure.step("Ввести невалидный промокод DC120"):
page.fill("#coupon_code", "DC120")

with allure.step("Нажать кнопку 'Применить купон'"):
page.click("button[name='apply_coupon']")
page.wait_for_timeout(2000)

with allure.step("Проверить сообщение об ошибке"):
assert page.is_visible("text=Неверный купон"), "Не появилось сообщение об ошибке"

with allure.step("Проверить, что сумма заказа не изменилась"):
current_total = checkout_page.get_order_total()
assert abs(current_total - initial_total) < 1, f"Сумма изменилась: {current_total} vs {initial_total}"