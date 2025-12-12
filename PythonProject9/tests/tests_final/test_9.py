import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.base_page import BasePage

@allure.feature("Авторизация")
class Test9:
    @allure.title("Регистрация нового пользователя")
    def test_register_new_user(self, main_page, auth_page, page: Page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("В главном меню сайта в хеддере нажать 'Мой аккаунт'"):
            main_page.go_to_my_account()

        with allure.step("Нажать кнопку 'Зарегистрироваться'"):
            auth_page.go_to_registration()

        with allure.step("Ввести имя в поле 'Имя пользователя'"):
            username = "test_user_" + generate_random_email().split('@')[0]

        with allure.step("Ввести корректный email в поле 'Адрес почты'"):
            email = generate_random_email()

        with allure.step("Ввести 20-ти значный пароль в поле 'Пароль'"):
            password = generate_random_password(20)

        with allure.step("Заполнить форму регистрации"):
            auth_page.register_user(username, email, password)

        with allure.step("Проверить сообщение об успешной регистрации и авторизацию"):
            assert auth_page.is_registration_successful(), "Регистрация не удалась"
        # Проверка, что пользователь авторизован
            assert page.is_visible("text=Выйти"), "Пользователь не авторизован"