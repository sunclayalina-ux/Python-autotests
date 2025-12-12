import pytest
import allure
import time
#from utils.network_helpers import Network, mock_coupon_api_response
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.helpers import generate_random_email, generate_random_password
from utils.network_helpers import SimpleNetworkInterceptor
from playwright.sync_api import sync_playwright, Playwright, Page
import logging
from utils.helpers import parse_price
from pages.main_page import MainPage
from pages.reg_page import RegPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.confirm_page import ConfirmPage


logger = logging.getLogger(__name__)


@allure.feature("Промокод2")
class Test14:
    @allure.title("Попытка применения промокода при недоступности сервера")
    @allure.description(
        """
        Шаги:
        1. Заполнить корзину любыми товарами
        2. Перейти к оформлению заказа
        3. Заблокировать исходящие запросы к API валидации промокодов
        4. Открыть поле для ввода промокода
        5. Ввести промокод GIVEMEHALYAVA
        6. Нажать кнопку «Применить купон»
        7. Перехватить запрос и заблокировать его
        8. Убедиться, что сумма не изменилась
        """)


    def test_case_14(self, playwright: Playwright, page: Page):
        with allure.step("Запуск браузера"):
            webkit = playwright.webkit
            browser_playwright = webkit.launch()
        with allure.step ("Блокировка ссылки на активацию промокода"):
            page.route("**/?wc-ajax=apply_coupon", lambda route: route.abort())



#@allure.feature("Промокод2")
#class Test14:
    #@allure.title("Попытка применения промокода при недоступности сервера")
    #def test_coupon_with_server_unavailable(self, selenium, main_page, cart_page, checkout_page):
        main_page.open()
        main_page.hover_pizza_card(0)
        main_page.add_pizza_to_cart(0)
        main_page.go_to_cart()
        cart_page.proceed_to_checkout()
        interceptor = SimpleNetworkInterceptor(selenium)
        interceptor.simulate_server_error()

        initial_total = checkout_page.get_order_total()
        print(f"Начальная сумма: {initial_total}")
        checkout_page.apply_coupon("GIVEMEHALYAVA")
        time.sleep(3)
        error_message = checkout_page.get_coupon_message()
        assert error_message, "Не появилось сообщение об ошибке"
        current_total = checkout_page.get_order_total()
        print(f"Текущая сумма: {current_total}")

        assert abs(current_total - initial_total) < 0.01, \
        f"Сумма изменилась: {current_total} vs {initial_total}"
        print("Тест пройден: промокод не применился из-за ошибки сервера")
