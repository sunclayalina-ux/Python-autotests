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
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.confirm_page import ConfirmPage


logger = logging.getLogger(__name__)


@allure.feature("Промокод")
class Test13:
    @allure.title("Попытка применения невалидного промокода")
    @allure.description(
        """
        Шаги:
        1. Заполнить корзину любыми товарами
        2. Перейти к оформлению заказа
        3. Открыть поле для ввода промокода
        4. Ввести промокод DC120
        5. Нажать кнопку «Применить купон»
        6. Убедиться, что сумма не изменилась
        """)

    def test_invalid_coupon_application(self, cart_page, checkout_page, auth_user_with_cart):
        cart_page.open("cart")
        cart_page.proceed_to_checkout()
        initial_total = checkout_page.get_order_total()
        checkout_page.apply_coupon("DC120")
        message = checkout_page.get_coupon_message()
        assert "Неверный" in message or "ошибка" in message.lower(), "Не появилось сообщение об ошибке"
        current_total = checkout_page.get_order_total()
        assert abs(current_total - initial_total) < 0.01, f"Сумма изменилась: {current_total} vs {initial_total}"
        pass
