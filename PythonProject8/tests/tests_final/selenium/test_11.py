import pytest
import allure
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


@allure.feature("Подтверждения заказа")
class Test11:
    @allure.title("Проверка подтверждения заказа")
    @allure.description(
        """
        
        Шаги:
        1. На странице подтверждения заказа проверить:
        - Список товаров, их количество и опции
        - Общую сумму заказа
        - Данные для доставки, адрес
        - Контактные данные, телефон и email
        - Выбранную дату и способ оплаты
        
        """)

    def test_order_confirmation_details(self, main_page, cart_page, checkout_page,
        confirm_page, registered_user, selenium):
        self.test_checkout_registered_user(main_page, cart_page, checkout_page,
        confirm_page, registered_user)
        assert confirm_page.get_order_items(), "Нет списка товаров в заказе"
        assert confirm_page.get_order_total() > 0, "Не отображается общая сумма"
        assert confirm_page.get_billing_address(), "Не отображается адрес доставки"
        assert confirm_page.get_payment_method(), "Не отображается способ оплаты"
        pass


