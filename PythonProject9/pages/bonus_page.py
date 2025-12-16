import logging
import allure
from selenium.webdriver.support import expected_conditions as ec
from base.base_page import BasePage
from configuration.links import Links
from models.bonus_models import BonusDataModel

logger = logging.getLogger(__name__)


class BonusPage(BasePage):
    PAGE_URL = Links.BONUS_URL
    USER_NAME_FIELD = ("id", "bonus_username")
    USER_PHONE_FIELD = ("id", "bonus_phone")
    SUBMIT_BUTTON = ("class name", "woocommerce-Button")
    SUCCESS_MESSAGE = ("xpath", "//div[@id='bonus_main']/h3")
    #ERROR_MESSAGE = ("id", "bonus_content")

    @allure.step("Открыть страницу бонусной программы")
    def open(self):
        self.driver.get(self.PAGE_URL)
        logger.info(f"Открыта страница: {self.PAGE_URL}")

    @allure.step("Заполнить поле 'Имя' значением: {name}")
    def fill_name(self, name: str):
        field = self.wait.until(ec.visibility_of_element_located(self.USER_NAME_FIELD))
        field.clear()
        if name:
            field.send_keys(name)
            logger.info(f"Заполнено поле 'Имя': {name}")

    @allure.step("Заполнить поле 'Телефон' значением: {phone}")
    def fill_phone(self, phone: str):
        field = self.wait.until(ec.visibility_of_element_located(self.USER_PHONE_FIELD))
        field.clear()
        if phone:
            field.send_keys(phone)
            logger.info(f"Заполнено поле 'Телефон': {phone}")

    @allure.step("Нажать кнопку 'Оформить карту'")
    def submit_form(self):
        button = self.wait.until(ec.element_to_be_clickable(self.SUBMIT_BUTTON))
        button.click()
        logger.info("Нажата кнопка 'Оформить карту'")

        try:
            alert = self.wait.until(ec.alert_is_present())
            alert.accept()
            logger.info("Принят алерт")
        except:
            logger.info("Алерт не появился")

    @allure.step("Заполнить всю форму: имя={name}, телефон={phone}")
    def fill_bonus_data(self, name: str, phone: str):
        with allure.step(f"Заполнение формы бонусной программы: {name}, {phone}"):
            data = BonusDataModel(name=name, phone=phone)
            logger.info(f"Заполнение формы бонусной программы: {data}")
            self.wait.until(
                ec.visibility_of_element_located(self.USER_NAME_FIELD)
            ).send_keys(data.name)
            self.wait.until(
                ec.visibility_of_element_located(self.USER_PHONE_FIELD)
            ).send_keys(data.phone)
            self.wait.until(
                ec.visibility_of_element_located(self.SUBMIT_BUTTON)
            ).click()
            self.wait.until(ec.alert_is_present()).accept()

    @allure.step("Проверить сообщение: {message}")
    def is_success_message(self, message: str):
        self.wait.until(
        ec.text_to_be_present_in_element(self.SUCCESS_MESSAGE, message)
        )
        logger.info(f"Проверка сообщения об успехе: {message}")

    @allure.step("Проверить заголовок страницы: {expected_title}")
    def is_title_correct(self, expected_title: str):
        actual_title = BasePage.get_page_title(self.driver)
        assert actual_title == expected_title, \
        f"Ожидался заголовок '{expected_title}', но получен '{actual_title}'"
        logger.info(f"Заголовок корректен: {actual_title}")
