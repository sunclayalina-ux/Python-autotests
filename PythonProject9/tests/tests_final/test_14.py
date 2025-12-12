import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage

@allure.title("14. Попытка применения промокода при недоступности сервера")
def test_coupon_with_server_unavailable(self, checkout_page, page, auth_user_with_cart):
with allure.step("Предусловие: Корзина не пуста, пользователь авторизован"):
page.goto("https://pizzeria.skillbox.cc/checkout/")

with allure.step("Заблокировать исходящие запросы к API валидации промокодов"):
# Блокируем запросы к API купонов
page.route("**/wp-json/**coupon**", lambda route: route.abort())

with allure.step("Открыть поле для ввода промокода"):
checkout_page.apply_coupon("")

with allure.step("Ввести валидный промокод GIVEMEHALYAVA"):
page.fill("#coupon_code", "GIVEMEHALYAVA")

with allure.step("Нажать кнопку 'Применить купон'"):
page.click("button[name='apply_coupon']")
page.wait_for_timeout(3000)

with allure.step("Проверить сообщение об ошибке"):
# Может быть разное поведение в зависимости от реализации
assert (page.is_visible("text=Не удалось применить промокод") or
page.is_visible("text=Неверный купон")), "Не появилось ожидаемое сообщение об ошибке"

with allure.step("Проверить, что скидка не применена"):
# Убедимся, что блок скидки не появился
assert not page.is_visible(".cart-discount"), "Скидка применилась при недоступном сервере"