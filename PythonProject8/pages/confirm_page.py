from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ConfirmPage(BasePage):
    ORDER_RECEIVED = (By.CLASS_NAME, "woocommerce-order-received")
    ORDER_NUMBER = (By.CLASS_NAME, "order-number")
    ORDER_DETAILS = (By.CLASS_NAME, "woocommerce-order-details")
    ORDER_ITEMS = (By.CSS_SELECTOR, ".order_item")
    BILLING_ADDRESS = (By.CLASS_NAME, "woocommerce-customer-details--billing")
    ORDER_TOTAL = (By.CSS_SELECTOR, ".order-total .amount")
    PAYMENT_METHOD = (By.CSS_SELECTOR, ".payment_method")
    DELIVERY_DATE = (By.CSS_SELECTOR, ".delivery-date")


    PAGE_URL = ORDER_URL = "https://pizzeria.skillbox.cc/checkout/"
    NAME_FIELD = ("id", "billing_first_name")
    LAST_NAME_FIELD = ("id", "billing_last_name")
    ADDRESS_FIELD = ("id", "billing_address_1")
    CITY_FIELD = ("id", "billing_city")
    STATE_FIELD = ("id", "billing_state")
    POSTCODE_FIELD = ("id", "billing_postcode")
    PHONE_FIELD = ("id", "billing_phone")
    BANK_PAYMENT_METHOD = ("xpath", "//input[@id='payment_method_bacs']")
    DELIVERY_PAYMENT_METOD = ("xpath", "//input[@id='payment_method_cod']")
    CHECKBOX = ("xpath", "//input[@type='checkbox']")
    DELIVERY_DATA = ("id", "order_date")
    CONFIRM_ORDER_BUTTON = ("id", "place_order")
    SUCCESS_MESSAGE_ASSERT_ORDER = (
        "xpath",
        "//p[@class='woocommerce-notice woocommerce-notice--success woocommerce-thankyou-order-received']",
    )
    TOTAL_PRICE_ASSERT_ORDER = (
        "xpath",
        "//th[@scope='row' and text()='Total:']/following-sibling::td/span[@class='woocommerce-Price-amount amount']",
    )
    PHONE_ASSERT_ORDER = ("xpath", './/p[@class="woocommerce-customer-details--phone"]')
    ALL_ASSERT_ADDRESS_ORDER = ("xpath", ".//address")



    def is_order_received(self) -> bool:
        return self.is_visible(*self.ORDER_RECEIVED)


    def get_order_number(self) -> str:
        return self.get_text(*self.ORDER_NUMBER)


    def get_order_items(self):
        elements = self.find_elements(*self.ORDER_ITEMS)
        return [el.text for el in elements]


    def get_billing_address(self) -> str:
        return self.get_text(*self.BILLING_ADDRESS)


    def get_order_total(self) -> float:
        from utils.helpers import parse_price
        total_text = self.get_text(*self.ORDER_TOTAL)
        return parse_price(total_text)


    def get_payment_method(self) -> str:
        return self.get_text(*self.PAYMENT_METHOD)
