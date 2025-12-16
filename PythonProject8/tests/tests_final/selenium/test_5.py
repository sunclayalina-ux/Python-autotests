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
from pages.pizza_page import PizzaPage


logger = logging.getLogger(__name__)

@allure.feature("Корзина")
class Test5:
    @allure.title("Просмотр и редактирование корзины")
    @allure.description(
        """
        Шаги:
        1. Добавить 2 пиццы в корзину, одна из которых с опцией сырный борт
        2. Перейти в корзину
        3. Проверить наличие всех 2 добавленных пицц, их количество и выбранные опции
        4. Увеличить количество для первой пиццы
        5. Нажать кнопку «Обновить корзину»
        6. Проверить пересчет суммы в корзине.
        
        """)
    def test_view_and_edit_cart1(self, main_page, cart_page):
        main_page.hover_pizza_card(2)
        main_page.add_pizza_to_cart(2)
        main_page.hover_pizza_card2(3)
        main_page.add_pizza_to_cart(3)
        main_page.go_to_cart()
        items_count = cart_page.get_items_count()
        assert items_count >= 2, f"В корзине меньше 2 товаров: {items_count}"
        initial_total = cart_page.get_cart_total()
        cart_page.increase_quantity(0)
        cart_page.update_cart()
        new_total = cart_page.get_cart_total()
        assert new_total > initial_total, f"Сумма не изменилась после увеличения количества: {new_total} <= {initial_total}"
        pass
