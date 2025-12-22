import logging
import allure
from selenium.webdriver.support import expected_conditions as ec
from base.base_page import BasePage
from configuration.links import Links
import time

logger = logging.getLogger(__name__)


class DesertsPage(BasePage):
    PAGE_URL = Links.DESERT_URL

    def add_desert_to_cart(self, desert_name):
        with allure.step(f"Добавление десерта {desert_name} в корзину"):
            desert_name_locator = (
                "xpath",
                f"//a[contains(@aria-label, '{desert_name}')]",
            )
            self.wait.until(ec.element_to_be_clickable(desert_name_locator)).click()
            logger.info(f"Добавлен {desert_name} в корзину")

    def select_category(self):
        category_name = "Десерты"
        dropdown = self.wait.until(
        ec.presence_of_element_located(("id", "product_cat"))
        )
        from selenium.webdriver.support.select import Select
        select = Select(dropdown)
        select.select_by_visible_text(category_name)

    def set_max_price_filter(self, max_price):
        price_field = self.wait.until(
        ec.presence_of_element_located(("id", "max_price"))
        )
        price_field.clear()
        price_field.send_keys(str(max_price))

    def apply_filters(self):
        self.wait.until(
        ec.element_to_be_clickable(("xpath", "//button[text()='Фильтр']"))
        ).click()
        time.sleep(2)

    def verify_prices_below_max(self, max_price):
        prices = self.wait.until(
        ec.presence_of_all_elements_located(("css selector", ".price .amount"))
        )
        for price_element in prices:
            price_text = price_element.text
            price = float(price_text.replace('₽', '').replace(',', '.').strip())
            assert price <= max_price, f"Цена {price} превышает {max_price}"
