from pages.base_page import BasePage
from playwright.sync_api import Page, expect
import pytest
import allure
from pages.main_page import MainPage
from pages.base_page import BasePage

@pytest.fixture()
class MenuPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.menu_tab = "a[href='http://pizzeria.skillbox.cc/product-category/menu/']"
        self.category_select = "div[id='woocommerce_product_categories-2'] span[class='widget-title']"
        self.desserts_option = "li[class='cat-item cat-item-31'] a"
        self.max_price_input = "input[name='max_price']"
        self.min_price_input = "input[name='min_price']"
        self.filter_btn = "button[class='button']"
        self.search_btn =  "button[type = 'submit']"
        #self.product_card = ".product-card"
        self.add_to_cart_btn = "https://pizzeria.skillbox.cc/product-category/menu/?add-to-cart=427"

    def go_to_menu(self):
        self.click(self.menu_tab)

    def select_desserts_category(self):
        self.select_option(self.category_select, "deserts")

    def set_max_price(self, price: int):
        self.fill(self.max_price_input, str(price))

    def apply_filters(self):
        self.click(self.filter_btn)

    def add_product_to_cart(self, index: int = 0):
        self.click(f"{self.product_card}:nth-child({index + 1}) {self.add_to_cart_btn}")