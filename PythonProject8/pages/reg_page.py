from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegPage(BasePage):
    REGISTER_BTN = (By.CSS_SELECTOR, "a[href='http://pizzeria.skillbox.cc/register/']")
    USERNAME_INPUT = (By.ID, "reg_username")
    EMAIL_INPUT = (By.ID, "reg_email")
    PASSWORD_INPUT = (By.ID, "reg_password")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[value='Зарегистрироваться']")
    SUCCESS_MESSAGE = (By.CLASS_NAME, ".content-inner.clearfix" or By.CSS_SELECTOR, "div[class ='content-page'] div")
    LOGIN_BTN = (By.CSS_SELECTOR, ".account")
    LOGOUT_BTN = (By.LINK_TEXT, "Выйти")
    LOGGED_IN_USER = (By.CLASS_NAME, "hello")
    #woocommerce - message

    PAGE_URL = MY_ACCOUNT_URL = "https://pizzeria.skillbox.cc/my-account/"
    #REGISTER_BUTTON = ("xpath", "//button[text()='Зарегистрироваться']")
    PAGE_URL = REGISTER_URL = "https://pizzeria.skillbox.cc/register/"
    SUBMIT_BTN = ("name", "register")
    MESSAGE_ELEMENT = ("css selector", ".content-page div")

    def go_to_registration(self):
        self.click(*self.REGISTER_BTN)


    def register_user(self, username: str, email: str, password: str):
        self.fill(*self.USERNAME_INPUT, username)
        self.fill(*self.EMAIL_INPUT, email)
        self.fill(*self.PASSWORD_INPUT, password)
        self.click(*self.SUBMIT_BTN)


    def is_registration_successful(self) -> bool:
        return self.is_visible(*self.SUCCESS_MESSAGE)


    def is_user_logged_in(self) -> bool:
        return self.is_visible(*self.LOGGED_IN_USER) or self.is_visible(*self.LOGOUT_BTN)
