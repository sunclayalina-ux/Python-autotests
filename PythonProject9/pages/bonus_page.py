from pages.base_page import BasePage
from playwright.sync_api import Page, expect
import pytest

class BonusPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.name_input = "#bonus_username"
        self.phone_input = "#bonus_phone"
        self.submit_btn = "button[name='bonus']"
        self.success_message = "div[id='bonus_main'] h3"
       #dialog_cofig = "button:has-text('OK')"

    def fill_bonus_form(self, name: str, phone: str):
        self.fill(self.name_input, name)
        self.fill(self.phone_input, phone)

    def submit_application(self):
        self.click(self.submit_btn)

    def is_application_successful(self) -> bool:
        return self.page.is_visible(self.success_message)