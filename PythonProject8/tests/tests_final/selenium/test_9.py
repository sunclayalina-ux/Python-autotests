import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.helpers import parse_price
import time
from pages.main_page import MainPage
from pages.reg_page import RegPage
import logging


logger = logging.getLogger(__name__)


@allure.feature("Авторизация")
class Test9:
    @allure.title("Регистрация нового пользователя")
    @allure.description(
        """
        Шаги:
        1. В главном меню сайта в хеддере нажать "Мой аккаунт"
        2. Нажать кнопку "Зарегистрироваться"
        3. Ввести имя в поле "Имя пользователя"
        4. Ввести корректный email в поле "Адрес почты"
        5. Ввести 20-ти значный пароль в поле "Пароль"
        6. Нажать кнопку "Зарегистрироваться"
        7. Дождаться сообщения об успешной регистрации нового пользователя.
        
        """)
    def test_register_new_user(self, main_page, reg_page, selenium):
        main_page.go_to_my_account()
        reg_page.go_to_registration()
        username = "test_user_" + generate_random_email().split('@')[0]
        email = generate_random_email()
        password = generate_random_password(20)
        reg_page.register_user(username, email, password)
        time.sleep(5)

        assert reg_page.is_registration_successful(), "Регистрация не удалась"
        assert reg_page.is_user_logged_in(), "Пользователь не авторизован после регистрации"
        pass
