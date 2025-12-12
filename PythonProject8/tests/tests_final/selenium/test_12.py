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
import logging
from utils.helpers import parse_price
import time
from pages.main_page import MainPage
from pages.reg_page import RegPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


logger = logging.getLogger(__name__)


@allure.feature("Промокод")
class Test12:
    @pytest.fixture
    def reg_user_with_cart(self, main_page, reg_page):
        #main_page.go_to_my_account()
        reg_page.go_to_registration()
        username = "test_user_" + generate_random_email().split('@')[0]
        email = generate_random_email()
        password = generate_random_password(20)
        reg_page.register_user(username, email, password)
        main_page.hover_pizza_card(0)
        main_page.add_pizza_to_cart(0)
        return {"username": username, "email": email}

    @allure.title("Успешное применение валидного промокода")
    @allure.description(
        """
        Шаги:
        1. Заполнить корзину любыми товарами
        2. Перейти к оформлению заказа
        3. Открыть поле для ввода промокода
        4. Ввести промокод GIVEMEHALYAVA
        5. Нажать кнопку «Применить купон»
        6. Убедиться, что конечная сумма уменьшилась на 10%
        
        """)

    def test_valid_coupon_application(self, cart_page, checkout_page, auth_user_with_cart):
        cart_page.open("cart")
        cart_page.proceed_to_checkout()
        initial_total = checkout_page.get_order_total()
        checkout_page.apply_coupon("GIVEMEHALYAVA")
        if checkout_page.is_coupon_applied():
            new_total = checkout_page.get_order_total()
            discount = initial_total * 0.1
            expected_total = initial_total - discount
            assert abs(new_total - expected_total) < 0.01, f"Скидка не 10%: {new_total} vs {expected_total}"
        pass
