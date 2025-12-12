from pages.base_page import BasePage
from playwright.sync_api import Page, expect
import pytest

class AuthPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # https: // pizzeria.skillbox.cc / my - account /
        self.register_btn = "#post-22 > div > div > div > div > form > p:nth-child(5) > button"
        # a[href = 'http://pizzeria.skillbox.cc/register/']

        self.username_input = "#reg_username"
        self.email_input = "#reg_email"
        self.password_input = "#reg_password"
        self.submit_btn = "button[name='register']"
        self.success_message = "div[class ='content-page'] div"


def go_to_registration(self):
    self.click(self.register_btn)

def register_user(self, username: str, email: str, password: str):
    self.fill(self.username_input, username)
    self.fill(self.email_input, email)
    self.fill(self.password_input, password)
    self.click(self.submit_btn)

def is_registration_successful(self) -> bool:
    return self.page.is_visible(self.success_message)