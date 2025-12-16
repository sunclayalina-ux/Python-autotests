import pytest
import allure
import time
#from utils.network_helpers import Network, mock_coupon_api_response
#from selenium import webdriver
#from selenium.webdriver.common.by import By
#from selenium.webdriver.common.keys import Keys
#from selenium.webdriver.support.ui import WebDriverWait
#from selenium.webdriver.support import expected_conditions as EC
#from selenium.webdriver.common.action_chains import ActionChains
#from selenium.webdriver.chrome.service import Service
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
from playwright.sync_api import Page, expect
from shared.locators import CheckoutLocators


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
    @pytest.fixture(scope="function")
    def setup_cart(self, playwright_page: Page):
        page = playwright_page
        page.goto("https://pizzeria.skillbox.cc")
        pizza = page.locator("[data-product_id='421']").first
        pizza.hover()
        page.locator(".add_to_cart_button").first.click()
        page.locator(".cart-contents").click()
        page.locator("text=Перейти к оплате").click()
        yield page

    def test_coupon_with_server_error(self, setup_cart):
        page = setup_cart

        with allure.step("Получаем исходную сумму"):
            total_locator = page.locator(CheckoutLocators.ORDER_TOTAL)
            initial_total_text = total_locator.text_content()
            initial_total = float(initial_total_text.replace('₽', '').strip())

        with allure.step("Блокировка ссылки на активацию промокода"):
            page.route("**/?wc-ajax=apply_coupon", lambda route: route.abort(
            status=500,
            content_type="application/json",
            body='{"success": false, "message": "Internal Server Error"}'
            )
            )

        with allure.step("Пробуем применить промокод"):
            page.locator(CheckoutLocators.COUPON_LINK).click()
            page.locator(CheckoutLocators.COUPON_INPUT).fill("GIVEMEHALYAVA")
            page.locator(CheckoutLocators.APPLY_COUPON_BTN).click()
            error_msg = page.locator(CheckoutLocators.COUPON_ERROR)
            expect(error_msg).to_be_visible(timeout=5000)

            error_text = error_msg.text_content()
            assert "ошибка" in error_text.lower() or "недоступен" in error_text.lower()

        with allure.step("Проверяем, что сумма не изменилась"):
            new_total_text = total_locator.text_content()
            new_total = float(new_total_text.replace('₽', '').strip())

            assert abs(new_total - initial_total) < 0.01, \
            f"Сумма изменилась при ошибке сервера: было {initial_total}, стало {new_total}"

        with allure.step("Проверяем, что скидка не применилась"):
            discount_elements = page.locator(CheckoutLocators.DISCOUNT_ELEMENT)
            assert discount_elements.count() == 0, "Найдена скидка при недоступном сервере"
