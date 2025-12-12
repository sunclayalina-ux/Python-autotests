from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MenuPage(BasePage):
    MENU_TAB = (By.CSS_SELECTOR, "a[href='http://pizzeria.skillbox.cc/product-category/menu/']")
    CATEGORY_SELECT = (By.NAME, "div[id='woocommerce_product_categories-2'] span[class='widget-title']")
    DESSERTS_OPTION = (By.CSS_SELECTOR, "li[class='cat-item cat-item-31'] a")
    MAX_PRICE_INPUT = (By.NAME, "max_price")
    MIN_PRICE_INPUT = (By.CSS_SELECTOR, "input[name='min_price']")
    FILTER_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    PRODUCT_CARD = (By.CSS_SELECTOR, ".product")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, ".add_to_cart_button")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".price")
    NO_PRODUCTS_MESSAGE = (By.CSS_SELECTOR, ".woocommerce-info")


    # CATEGORY_SELECT = (By.NAME, "product_cat")
    # DESSERTS_OPTION = (By.CSS_SELECTOR, "option[value='deserts']")
    # self.max_price_input = "input[name='max_price']"

    # filter_btn = "button[class='button']"
    # search_btn =  "button[type = 'submit']"
    # self.product_card = ".product-card"
    # add_to_cart_btn = "https://pizzeria.skillbox.cc/product-category/menu/?add-to-cart=427"


    def select_desserts_category(self):
        self.select_option_by_value(*self.CATEGORY_SELECT, "deserts")


    def set_max_price(self, price: int):
        self.fill(*self.MAX_PRICE_INPUT, str(price))


    def apply_filters(self):
        self.click(*self.FILTER_BTN)


    def add_product_to_cart(self, index: int = 0):
        elements = self.find_elements(*self.ADD_TO_CART_BTN)
        if index < len(elements):
            elements[index].click()


    def get_product_prices(self):
        from utils.helpers import parse_price
        elements = self.find_elements(*self.PRODUCT_PRICE)
        return [parse_price(el.text) for el in elements]


    def filter_desserts_by_price(self, max_price: int):
        self.select_desserts_category()
        self.set_max_price(max_price)
        self.apply_filters()
