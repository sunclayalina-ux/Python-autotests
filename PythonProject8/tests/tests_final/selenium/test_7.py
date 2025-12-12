import pytest
from selenium import webdriver
from selenium.webdriver.common import action_chains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import allure
import logging
from pages.main_page import MainPage
from pages.cart_page import CartPage


logger = logging.getLogger(__name__)


class Test7:
    @allure.title("Удаление товара из корзины")
    @allure.description(
        """
        Шаги:
        1. Добавить 2 пиццы в корзину
        2. Перейти в корзину
        3. В корзине нажать на кнопку удалить "Крестик" рядом с позицией
        4. В корзине навести курсор на цифру с количеством другой пиццы и нажать на стрелку "Вниз"
        5. Нажать кнопку «Обновить корзину»
        6. Проверить обновление суммы  
        """)
    def test_remove_item_from_cart(self, main_page, cart_page):
        main_page.hover_pizza_card(0)
        main_page.add_pizza_to_cart(0)
        main_page.hover_pizza_card(1)
        main_page.add_pizza_to_cart(1)
        initial_header_total = main_page.get_cart_total()
        main_page.go_to_cart()
        cart_initial_total = cart_page.get_cart_total()
        cart_page.remove_item_from_cart(0)
        time.sleep(2)
        new_cart_total = cart_page.get_cart_total()
        assert new_cart_total < cart_initial_total, "Сумма не уменьшилась после удаления"
        main_page.open()
        new_header_total = main_page.get_cart_total()
        assert new_header_total < initial_header_total, "Счетчик в шапке не обновился"
        pass
