import pytest
import allure
from utils.helpers import generate_random_email, generate_random_password, get_tomorrow_date
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import logging
from utils.helpers import parse_price
import time
from pages.main_page import MainPage
from pages.reg_page import RegPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.confirm_page import ConfirmPage


logger = logging.getLogger(__name__)


@allure.feature("Оформление заказа")
class Test10:
    @pytest.fixture
    def registered_user(self, main_page, reg_page):
        main_page.go_to_my_account()
        reg_page.go_to_registration()
        username = "test_user_" + generate_random_email().split('@')[0]
        email = generate_random_email()
        password = generate_random_password(20)
        reg_page.register_user(username, email, password)
        return {"username": username, "email": email}

    @allure.title("Оформление заказа зарегистрированным пользователем")
    @allure.description(
        """
        Шаги:
        1. Перейти в корзину
        2. Нажать «Перейти к оплате»
        3. Заполнить данные для доставки
        4. Выбрать дату доставки "завтра"
        5. Выбрать способ оплаты "Оплата при доставке"
        6. Нажать чекбокс условий
        7. Подтвердить заказ
        
        """)

    def test_checkout_registered_user(self, main_page, cart_page, checkout_page,
        confirm_page, registered_user):
        main_page.hover_pizza_card(0)
        main_page.add_pizza_to_cart(0)
        main_page.go_to_cart()
        cart_page.proceed_to_checkout()
        checkout_page.fill_billing_details(
        first_name="Иван",
        last_name="Петров",
        address="ул. Тестовая, д. 1",
        city="Москва",
        phone="+79999999999",
        email=registered_user["email"]
        )
        tomorrow = get_tomorrow_date()
        checkout_page.select_delivery_date(tomorrow)
        checkout_page.select_cash_payment()
        checkout_page.accept_terms()
        checkout_page.place_order()
        assert confirm_page.is_order_received(), "Заказ не был подтвержден"
        pass
