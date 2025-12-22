import logging
import allure
from selenium.webdriver.common import action_chains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from base.base_page import BasePage
from configuration.links import Links
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains
import time
import re


logger = logging.getLogger(__name__)


class MenuPage(BasePage):
    PAGE_URL = Links.MENU_URL
    MENU_TAB = ("xpath", "//a[contains(text(), 'Меню')]")
    DESSERTS_SECTION = ("ID", '//*[@id="menu-item-391"]/a')
    PRICE_FILTER_MAX = ("xpath", '//*[contains(@class, "ui-slider-handle ui-state-default ui-corner-all")][2]')
    PRICE_FILTER_BUTTON = ("xpath", "//button[contains(text(), 'Применить')]")
    DESSERT_ITEMS = ("xpath", "//ul[@class='products columns-4']")
    ADD_DESSERT_BUTTON = ("xpath", "//a[contains(@class, 'add_to_cart_button')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.By = None

    @allure.step("Открытие вкладки Меню")
    def open_menu(self):
        self.wait.until(ec.element_to_be_clickable(self.MENU_TAB)).click()
        logger.info("Открыта вкладка Меню")

    @allure.step("Выбор раздела Десерты в меню")
    def select_desserts_section(self, section_name="Десерты"):
        desserts_select = self.wait.until(
        ec.element_to_be_clickable((By.XPATH, f"//a[text()='{section_name}']"))
        )
        desserts_select.click()
        logger.info("Выбран раздел Десерты")
        return self

    @allure.step("Установка фильтра по максимальной цене")
    def set_max_price_filter(self, max_price=130):
        right_slider = self.wait.until(
        ec.element_to_be_clickable(self.PRICE_FILTER_MAX)
        )
        actions = ActionChains(self.driver)
        actions.click_and_hold(right_slider).move_by_offset(50, 0).perform()
        actions.release().perform()
        time.sleep(5)
        logger.info(f"Установлена максимальная цена: {130}")

    @allure.step("Применение фильтров")
    def apply_filters(self):
        self.wait.until(ec.element_to_be_clickable(self.PRICE_FILTER_BUTTON)).click()
        logger.info("Фильтры применены")

    @allure.step("Получение списка десертов после фильтрации")
    def get_filtered_desserts(self):
        items = self.wait.until(
        ec.presence_of_all_elements_located(self.DESSERT_ITEMS)
        )
        dessert_names = []
        for item in items:
            name = item.find_element("xpath", ".//h3").text
            price = item.find_element("xpath", ".//span[@class='price']").text
            dessert_names.append({"name": name, "price": price})
            logger.info(f"Найдено {len(dessert_names)} десертов после фильтрации")
            return dessert_names

    @allure.step("Добавление десерта в корзину")
    def add_dessert_to_cart(self, dessert_name=None):
        if dessert_name:
            dessert_locator = (
            "xpath",
            f"//li[contains(@class, 'product') and .//h2[contains(text(), '{dessert_name}')]]//a[contains(@class, 'add_to_cart_button')]"
            )
        else:
            dessert_locator = (
            "xpath",
            "(//li[contains(@class, 'product')]//a[contains(@class, 'add_to_cart_button')])[1]"
            )

            self.wait.until(ec.element_to_be_clickable(dessert_locator)).click()
            logger.info(f"Десерт '{dessert_name if dessert_name else 'первый доступный'}' добавлен в корзину")
