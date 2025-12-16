from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, "tbody tr:nth-child(1) td:nth-child(3) a:nth-child(1)")
    QUANTITY_INPUT = (By.CSS_SELECTOR, ".qty")
    QUANTITY_UP = (By.CSS_SELECTOR, ".plus")
    QUANTITY_DOWN = (By.CSS_SELECTOR, ".minus")
    REMOVE_ITEM = (By.CSS_SELECTOR, ".remove")
    UPDATE_CART_BTN = (By.NAME, "update_cart")
    #CARD_UPDATE_BUTTON = (By.XPATH, "//button[@value='Обновить корзину']")

    CART_TOTAL = (By.CSS_SELECTOR, ".cart_totals .amount")
    PROCEED_TO_CHECKOUT_BTN = (By.CLASS_NAME, "checkout-button")
    ITEM_NAME = (By.CSS_SELECTOR, ".product-name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".product-price")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, ".cart-empty")
    SUBTOTAL = (By.CSS_SELECTOR, ".cart-subtotal .amount")
    #PAGE_URL = Links.PIZZA_URL
    PIZZA_URL = "https://pizzeria.skillbox.cc/product-category/menu/pizza/"
    CART_URL = "https://pizzeria.skillbox.cc/cart/"
    ADD_CART_BUTTON = (By.CSS_SELECTOR, '[data-product_id="419"].add_to_cart_button')


    CODE_FIELD = (By.ID, "coupon_code")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[value='Применить купон']")
    MESSAGE = (By.CSS_SELECTOR, "div.woocommerce-message[role='alert']")
    NEGATIVE_MESSAGE = (By.XPATH, "//ul[@role='alert']/li")
    MOVE_TO_PAYMENT_BUTTON = (
        By.CSS_SELECTOR,
        ".wc-proceed-to-checkout .checkout-button",
    )
    TOTAL_PRICE = (By.XPATH, "//tr[@class='cart-subtotal']//bdi")
    PRICE_WITH_PROMO = (By.XPATH, "//tr[@class='order-total']//bdi")


    def get_items_count(self) -> int:
        return len(self.find_elements(*self.CART_ITEMS))


    def increase_quantity(self, index: int = 0, times: int = 1):
        elements = self.find_elements(*self.QUANTITY_UP)
        if index < len(elements):
            for _ in range(times):
                elements[index].click()


    def decrease_quantity(self, index: int = 0):
        elements = self.find_elements(*self.QUANTITY_DOWN)
        if index < len(elements):
            elements[index].click()


    def remove_item_from_cart(self, index: int = 0):
        elements = self.find_elements(*self.REMOVE_ITEM)
        if index < len(elements):
            elements[index].click()


    def update_cart(self):
        self.click(*self.UPDATE_CART_BTN)
        import time
        time.sleep(2)


    def get_cart_total(self) -> float:
        from utils.helpers import parse_price
        try:
            total_text = self.get_text(*self.CART_TOTAL)
            return parse_price(total_text)
        except:
            return 0.0


    def proceed_to_checkout(self):
        self.click(*self.PROCEED_TO_CHECKOUT_BTN)


    def get_item_names(self):
        elements = self.find_elements(*self.ITEM_NAME)
        return [el.text for el in elements]


    def get_item_prices(self):
        from utils.helpers import parse_price
        elements = self.find_elements(*self.ITEM_PRICE)
        return [parse_price(el.text) for el in elements]


    def is_cart_empty(self) -> bool:
        return self.is_visible(*self.EMPTY_CART_MESSAGE)
