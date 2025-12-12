from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.helpers import generate_random_phone
import random


class BonusPage(BasePage):
    NAME_INPUT = (By.ID, "bonus_username")
    PHONE_INPUT = (By.ID, "bonus_phone")
    SUBMIT_BTN = (By.CLASS_NAME, "woocommerce-Button")
    SUCCESS_MESSAGE = (By.XPATH, "//div[@id='bonus_main']/h3")
    #SUCCESS_MESSAGE = (By.CLASS_NAME, "bonus-success")
    ERROR_MESSAGE = (By.CLASS_NAME, "bonus-error")
    #SUBMIT_BTN = (By.CSS_SELECTOR, "button[name='bonus']")
    # success_message = "div[id='bonus_main'] h3"
    # dialog_cofig = "button:has-text('OK')"

    #PAGE_URL = BONUS_URL
    BONUS_URL = "https://pizzeria.skillbox.cc/bonus/"
    #USER_NAME_FIELD = (By.ID, "bonus_username")
    #USER_PHONE_FIELD = (By.ID, "bonus_phone")
    #SUBMIT_BUTTON = ("By.CLASS_NAME, "woocommerce-Button")


    def fill_bonus_form(self, name: str, phone: str):
        self.fill(*self.NAME_INPUT, name)
        self.fill(*self.PHONE_INPUT, phone)


    def submit_application(self):
        self.click(*self.SUBMIT_BTN)


    def is_application_successful(self) -> bool:
        return self.is_visible(*self.SUCCESS_MESSAGE)


    def get_success_message(self) -> str:
        return self.get_text(*self.SUCCESS_MESSAGE)
