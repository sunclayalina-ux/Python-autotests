from pages.base_page import BasePage
from playwright.sync_api import Page, expect
import pytest

class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name_input = "#billing_first_name"
        self.last_name_input = "#billing_last_name"
        self.address_input = "#billing_address_1"
        self.city_input = "#billing_city"
        self.city_postcode = "#billing_postcode"
        self.phone_input = "#billing_phone"
        self.email_input = "#billing_email"
        self.delivery_date_input = "#order_date"
        self.cash_payment = "#payment_method_cod"
        self.terms_checkbox = "#terms"

        self.coupon_link = ".showcoupon"
        self.coupon_input = "#coupon_code"
        self.apply_coupon_btn = "button[name='apply_coupon']"

        self.discount_element = ".cart-discount"
        self.coupon_message = ".woocommerce-message"
        self.coupon_error = ".woocommerce-error"
        self.place_order_btn = "#place_order"

        self.order_received = ".woocommerce-notice.woocommerce-notice--success.woocommerce-thankyou-order-received"
        self.order_number = "li[class='woocommerce-order-overview__order order'] strong"


    def fill_billing_details(self, first_name: str, last_name: str, address: str,
        city: str, phone: str, email: str):
        self.fill(self.first_name_input, first_name)
        self.fill(self.last_name_input, last_name)
        self.fill(self.address_input, address)
        self.fill(self.city_input, city)
        self.fill(self.phone_input, phone)
        self.fill(self.email_input, email)

    def select_delivery_date(self, date: str):
        self.fill(self.delivery_date_input, date)

    def select_cash_payment(self):
        self.click(self.cash_payment)

    def accept_terms(self):
        self.click(self.terms_checkbox)

    def place_order(self):
        self.click(self.place_order_btn)

    def is_order_received(self) -> bool:
        return self.page.is_visible(self.order_received)

    def apply_coupon(self, coupon_code: str):
        self.click(self.coupon_link)
        self.fill(self.coupon_input, coupon_code)
        self.click(self.apply_coupon_btn)

    def is_coupon_applied(self) -> bool:
        return self.page.is_visible(self.discount_element)

    def get_order_total(self) -> float:
        total_text = self.page.text_content(".order-total .amount")
        return float(total_text.replace('₽', '').replace(',', '.').strip())