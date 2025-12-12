import pytest
from selenium import webdriver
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


logger = logging.getLogger(__name__)


class Test2:
    @allure.title("Переход к детальному описанию пиццы")
    @allure.description(
        """
        Шаги:
        1. Нажать на изображение пиццы в слайдере (не на кнопку)
        2. Проверить переход на страницу описания
        """)
    def test_go_to_pizza_details(self, main_page, pizza_page):
        main_page.hover_pizza_card(0)
        main_page.click_pizza_image(0)
        assert pizza_page.is_visible(*pizza_page.PIZZA_TITLE), "Не произошел переход на страницу описания пиццы"
        pass
