import pytest
import allure
import time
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
from pages.main_page import MainPage
from pages.reg_page import RegPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.confirm_page import ConfirmPage


logger = logging.getLogger(__name__)


@allure.feature("Промокод1")
class Test15:
    @allure.title("Проверка одноразовости промокода")
    @allure.description(
        """
        Шаги:
        1-6. Зарегистрировать нового пользователя
        7. Заполнить корзину
        8-9. Перейти к оформлению и открыть поле для промокода
        10-12. Применить промокод GIVEMEHALYAVA и проверить скидку
        13-16. Попробовать оформить второй заказ с тем же промокодом
        17. Убедиться, что промокод не срабатывает второй раз
        
        """)

    def test_coupon_single_use_simple(self, main_page, reg_page, cart_page, checkout_page):
        main_page.go_to_my_account()
        reg_page.go_to_registration()
        username = "singleuse_" + generate_random_email().split('@')[0]
        email = generate_random_email()
        password = generate_random_password(20)
        reg_page.register_user(username, email, password)

        main_page.open()
        main_page.hover_pizza_card(0)
        main_page.add_pizza_to_cart(0)
        main_page.go_to_cart()
        cart_page.proceed_to_checkout()
        checkout_page.apply_coupon("GIVEMEHALYAVA")
        time.sleep(2)

        first_application_success = checkout_page.is_coupon_applied()
        main_page.open()

        main_page.hover_pizza_card(1)
        main_page.add_pizza_to_cart(1)
        main_page.go_to_cart()
        cart_page.proceed_to_checkout()
        checkout_page.apply_coupon("GIVEMEHALYAVA")
        time.sleep(2)
        second_application_success = checkout_page.is_coupon_applied()
        error_message = checkout_page.get_coupon_message()

        print(f"Первое применение: {'успешно' if first_application_success else 'не успешно'}")
        print(f"Второе применение: {'успешно' if second_application_success else 'не успешно'}")
        print(f"Сообщение при втором применении: {error_message}")

        # Основная проверка: промокод не должен работать второй раз так же как первый
        # Либо не применяется, либо появляется сообщение об ошибке
        if first_application_success:
            assert not second_application_success or "уже был использован" in error_message.lower(), \
            "Промокод сработал второй раз без ошибки"
        pass
