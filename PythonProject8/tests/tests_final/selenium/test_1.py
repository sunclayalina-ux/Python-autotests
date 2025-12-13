import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import allure
import logging
from utils.helpers import parse_price
from pages.main_page import MainPage
import time


logger = logging.getLogger(__name__)


@allure.feature("Главная страница")
class Test1:
    @allure.title("Добавление пиццы в корзину со слайдера на главной странице")
    @allure.description (
        """
        Шаги:
        1. Навести курсор на любую пиццу в слайдере
        2. Убедиться, что появилась кнопка "В корзину"
        3. Нажать кнопку "В корзину"
        4. Проверить, что сумма корзины увеличилась на стоимость добавленной пиццы
        """)

    def test_add_pizza_from_slider(self, main_page):
        #main_page.debug_find_pizzas
        main_page.hover_pizza_by_id(421)
        assert main_page.is_add_to_cart_visible()
        initial_total = main_page.get_cart_total()
        print(f"Начальная сумма: {initial_total}")

        main_page.add_pizza_to_cart()

        time.sleep(3)
        new_total = main_page.get_cart_total()
        print(f"Новая сумма: {new_total}")
        assert new_total > initial_total, f"Сумма корзины не увеличилась: {new_total} <= {initial_total}"
        pass
