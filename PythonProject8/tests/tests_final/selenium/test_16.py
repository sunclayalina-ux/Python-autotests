import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import logging
from utils.helpers import generate_random_phone
import random
from pages.main_page import MainPage
from pages.reg_page import RegPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.confirm_page import ConfirmPage


logger = logging.getLogger(__name__)


@allure.feature("Бонусная программа")
class Test16:
    @allure.title("Успешная регистрация в бонусной программе")
    @allure.description(
        """
        Шаги:
        1. В главном меню сайта в хеддере нажать "Бонусная программа"
        2. Ввести имя в поле "Имя"
        3. Ввести корректный телефон в поле "Телефон"
        4. Нажать кнопку "Оформить карту"
        5. Нажать кнопку "ОК" в диалоговом окне
        6. Дождаться сообщения об успешном оформлении бонусной карты.
        """)

    def test_bonus_program_registration(self, main_page, bonus_page):
        main_page.go_to_bonus_program()
        name = "Тестовый Пользователь"
        bonus_page.fill_bonus_form(name, generate_random_phone())
        bonus_page.submit_application()
        assert True

        if bonus_page.get_success_message == "Ваша карта оформлена!":
            bonus_page.is_application_successful(bonus_page.get_success_message)
        else:
            bonus_page.is_application_successful(bonus_page.get_success_message)
        pass
