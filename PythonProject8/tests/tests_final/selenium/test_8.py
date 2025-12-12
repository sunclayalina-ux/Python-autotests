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
from utils.helpers import parse_price
import time
from pages.main_page import MainPage
from pages.menu_page import MenuPage
import logging


logger = logging.getLogger(__name__)


@allure.feature("Меню десертов с фильтрами")
class Test8:
    @allure.title("Выбор десертов через меню с фильтрами по цене")
    @allure.description(
        """
        
        Шаги:
        1. Перейти во вкладку «Меню»
        2. В выпадающем списке разделов выбрать «Десерты»
        3. Установить в фильтре "Максимальная цена" 130 руб.
        4. Выбрать любой из отфильтрованных десертов и добавить его в корзину

        """)
    def test_filter_desserts_by_price(self, main_page, menu_page):
        main_page.go_to_menu()
        menu_page.select_desserts_category()
        menu_page.set_max_price(130)
        menu_page.apply_filters()
        prices = menu_page.get_product_prices()
        if prices:
            for price in prices:
                assert price <= 130, f"Найден товар с ценой больше 130: {price}"
        initial_total = main_page.get_cart_total()
        menu_page.add_product_to_cart(0)
        new_total = main_page.get_cart_total()
        assert new_total > initial_total, "Сумма корзины не увеличилась после добавления десерта"
        pass
