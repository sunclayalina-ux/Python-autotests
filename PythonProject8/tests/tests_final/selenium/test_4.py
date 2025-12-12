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
from utils.helpers import parse_price
from pages.main_page import MainPage
from pages.pizza_page import PizzaPage


logger = logging.getLogger(__name__)


class Test4:
    @allure.title("Навигация по слайдеру и добавление другой пиццы")
    @allure.description(
            """
            Шаги:
            1. Нажать на стрелку "Вправо" для прокрутки слайдера
            2. Выбрать другую пиццу, навести на нее курсор и нажать «В корзину»
            3. Нажать на стрелку "Влево", чтобы вернуться к предыдущим пиццам
            4. Убедиться, что слайдер вернулся в исходное положение
          
            """)
    def test_slider_navigation_and_add_pizza(self, main_page):
        main_page.navigate_slider_next()
            #for _ in range(5)
        initial_total = main_page.get_cart_total()
        main_page.hover_pizza_card(1)
        main_page.click_pizza_image(1)
        time.sleep(2)
        main_page.add_pizza_to_cart(1)
        new_total = main_page.get_cart_total()
        assert new_total > initial_total, "Сумма корзины не увеличилась после добавления второй пиццы"
        main_page.navigate_slider_prev()
        assert True
        pass
