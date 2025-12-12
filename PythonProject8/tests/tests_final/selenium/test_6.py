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

class Test6:
    @allure.title("Изменение количества товара в корзине")
    @allure.description(
                """
                
                Шаги:
                1. Добавить 2 пиццы в корзину
                2. Перейти в корзину
                3. В корзине, навести курсор на цифру с количеством, до появления стрелок "Вверх и Вниз"
                4. Нажать дважды на стрелку "Вверх" рядом с позицией
                5. Нажать кнопку «Обновить корзину»
                6. Проверить увеличение суммы заказа.
                        
                """)
    def test_change_product_quantity(self, main_page, cart_page):
        main_page.hover_pizza_card(0)
        main_page.add_pizza_to_cart(0)
        main_page.go_to_cart()
        initial_total = cart_page.get_cart_total()
        cart_page.increase_quantity(0, times=2)
        current_total = cart_page.get_cart_total()
        cart_page.update_cart()
        new_total = cart_page.get_cart_total()
        assert new_total > initial_total, f"Сумма не увеличилась после обновления: {new_total} <= {initial_total}"
        pass
