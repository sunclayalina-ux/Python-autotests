from pages.base_page import BasePage
from playwright.sync_api import Page, expect
import pytest


@pytest.fixture()
class MainPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.pizza_card = "https://pizzeria.skillbox.cc/product/%d0%bf%d0%b8%d1%86%d1%86%d0%b0-4-%d0%b2-1/"
        self.add_to_cart_btn = "#accesspress_store_product-5 > ul > div > div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart"
        self.pizza_image = "#accesspress_store_product-5 > ul > div > div > li:nth-child(5) > div > a:nth-child(1)"
        self.cart_counter = ".cart-contents"

        self.cart_total = "tr[class='order-total'] bdi:nth-child(1)"

        self.slider_next = "a[aria-label='next']"
        self.slider_prev = "a[aria-label='previous']"

        self.my_account_btn = "#menu-item-30 > a"
        self.bonus_program_btn = "li[id='menu-item-363'] a"


    def hover_pizza_card(self, index: int = 0):
        self.hover(f"{self.pizza_card}:nth-child({index + 1})")


    def is_add_to_cart_visible(self, index: int = 0) -> bool:
        return self.page.is_visible(f"{self.pizza_card}:nth-child({index + 1}) {self.add_to_cart_btn}")


    def add_pizza_to_cart(self, index: int = 0):
        self.click(f"{self.pizza_card}:nth-child({index + 1}) {self.add_to_cart_btn}")


    def click_pizza_image(self, index: int = 0):
        self.click(f"{self.pizza_card}:nth-child({index + 1}) {self.pizza_image}")


    def get_cart_total(self) -> float:
        total_text = self.page.text_content(self.cart_total)
        return float(total_text.replace('₽', '').replace(',', '.').strip())


    def navigate_slider_next(self):
        self.click(self.slider_next)


    def navigate_slider_prev(self):
        self.click(self.slider_prev)


    def go_to_my_account(self):
        self.click(self.my_account_btn)


    def go_to_bonus_program(self):
        self.click(self.bonus_program_btn)
