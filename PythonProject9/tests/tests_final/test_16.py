import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


import pytest
import allure
from utils.helpers import generate_random_phone


@allure.feature("Бонусная программа")
class TestBonusProgram:
"""Тесты бонусной программы"""

@allure.title("16. Успешная регистрация в бонусной программе")
def test_bonus_program_registration(self, main_page, page):
with allure.step("Предусловие: Открыта главная страница"):
main_page.navigate()

with allure.step("В главном меню сайта в хеддере нажать 'Бонусная программа'"):
main_page.go_to_bonus_program()

with allure.step("Ввести имя в поле 'Имя'"):
name = "Тестовый Пользователь"
page.fill("#bonus_name", name)

with allure.step("Ввести корректный телефон в поле 'Телефон'"):
phone = generate_random_phone()
page.fill("#bonus_phone", phone)

with allure.step("Нажать кнопку 'Оформить карту'"):
# Обрабатываем диалоговое окно
with page.expect_event("dialog") as dialog_info:
page.click("text=Оформить карту")
dialog = dialog_info.value
assert "Подтвердите действие" in dialog.message
dialog.accept()

with allure.step("Проверить сообщение об успешном оформлении"):
assert page.is_visible("text=Ваша карта оформлена"), "Не появилось сообщение об успешном оформлении"
assert page.is_visible("text=Бонусная программа"), "Не отображается страница бонусной программы"