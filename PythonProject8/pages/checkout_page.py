from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "billing_first_name")
    LAST_NAME_INPUT = (By.ID, "billing_last_name")
    ADDRESS_INPUT = (By.ID, "billing_address_1")
    CITY_INPUT = (By.ID, "billing_city")
    STATE_INPUT = (By.CSS_SELECTOR, "billing_state")
    CITY_POSTCODE = (By.CSS_SELECTOR, "billing_postcode")
    PHONE_INPUT = (By.ID, "billing_phone")
    EMAIL_INPUT = (By.ID, "billing_email")
    DELIVERY_DATE_INPUT = (By.ID, "delivery_date")
    CASH_PAYMENT = (By.ID, "payment_method_cod")
    TERMS_CHECKBOX = (By.ID, "terms")
    PLACE_ORDER_BTN = (By.ID, "place_order")
    COUPON_LINK = (By.CLASS_NAME, "showcoupon")
    COUPON_INPUT = (By.ID, "coupon_code")
    #//input [@name=' coupon_code']
    APPLY_COUPON_BTN = (By.NAME, "apply_coupon")
    #//button [@name=' apply_coupon']
    DISCOUNT_ELEMENT = (By.CLASS_NAME, "cart-discount")
    COUPON_MESSAGE = (By.CLASS_NAME, "woocommerce-message")
    COUPON_ERROR = (By.CLASS_NAME, "woocommerce-error")
    ORDER_TOTAL = (By.CSS_SELECTOR, ".order-total .amount")
    ORDER_DETAILS = (By.CLASS_NAME, "woocommerce-order-details")
    # CREATE_ACCOUNT_CHECKBOX = (By.ID, "createaccount")

    COUPON_APPLIED_MESSAGE = (By.CSS_SELECTOR, ".woocommerce-message")
    COUPON_ERROR_MESSAGE = (By.CSS_SELECTOR, ".woocommerce-error")
    COUPON_ALREADY_USED = (By.XPATH, "//li[contains(text(), 'уже был использован')]")
    ORDER_TOTAL_WITHOUT_DISCOUNT = (By.CSS_SELECTOR, ".cart-subtotal .amount")
    DISCOUNT_AMOUNT = (By.CSS_SELECTOR, ".cart-discount .amount")

    #delivery_date_input = "#order_date"
    #coupon_link = ".showcoupon"
    #apply_coupon_btn = "button[name='apply_coupon']"
    #discount_element = ".cart-discount"
    #coupon_message = ".woocommerce-message"
    #coupon_error = ".woocommerce-error"
    #place_order_btn = "#place_order"
    #order_received = ".woocommerce-notice.woocommerce-notice--success.woocommerce-thankyou-order-received"
    #order_number = "li[class='woocommerce-order-overview__order order'] strong"

    def fill_billing_details(self, first_name: str, last_name: str, address: str,
                             city: str, phone: str, email: str):
        self.fill(*self.FIRST_NAME_INPUT, first_name)
        self.fill(*self.LAST_NAME_INPUT, last_name)
        self.fill(*self.ADDRESS_INPUT, address)
        self.fill(*self.CITY_INPUT, city)
        self.fill(*self.PHONE_INPUT, phone)
        self.fill(*self.EMAIL_INPUT, email)


    def select_delivery_date(self, date: str):
        self.fill(*self.DELIVERY_DATE_INPUT, date)


    def select_cash_payment(self):
        self.click(*self.CASH_PAYMENT)


    def accept_terms(self):
        element = self.find_element(*self.TERMS_CHECKBOX)
        if not element.is_selected():
            element.click()


    def place_order(self):
        self.click(*self.PLACE_ORDER_BTN)


    def apply_coupon(self, coupon_code: str):
        if not self.is_visible(*self.COUPON_INPUT):
            self.click(*self.COUPON_LINK)
        self.fill(*self.COUPON_INPUT, coupon_code)
        self.click(*self.APPLY_COUPON_BTN)
        import time
        time.sleep(2)


    def is_coupon_applied(self) -> bool:
        return self.is_visible(*self.DISCOUNT_ELEMENT)


    def get_order_total(self) -> float:
        from utils.helpers import parse_price
        try:
            total_text = self.get_text(*self.ORDER_TOTAL)
            return parse_price(total_text)
        except:
            return 0.0


    def get_coupon_message(self) -> str:
        if self.is_visible(*self.COUPON_MESSAGE):
            return self.get_text(*self.COUPON_MESSAGE)
        elif self.is_visible(*self.COUPON_ERROR):
            return self.get_text(*self.COUPON_ERROR)
        return ""


    def get_order_total_without_discount(self) -> float:
        from utils.helpers import parse_price
        try:
            total_text = self.get_text(*self.ORDER_TOTAL_WITHOUT_DISCOUNT)
            return parse_price(total_text)
        except:
            return self.get_order_total()


    def get_discount_amount(self) -> float:
        from utils.helpers import parse_price
        try:
            discount_text = self.get_text(*self.DISCOUNT_AMOUNT)
            return parse_price(discount_text)
        except:
            return 0.0


    def is_coupon_already_used(self) -> bool:
        return self.is_visible(*self.COUPON_ALREADY_USED, timeout=5)
