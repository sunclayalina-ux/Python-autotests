from utils.logger import setup_logger
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.logger = setup_logger(self.__class__.__name__)

    @allure.step("Поиск элемента: {locator}")
    def find_element(self, locator, element_name=""):
        self.logger.info(f"Поиск элемента: {element_name} - {locator}")
        return self.driver.find_element(*locator)

    @allure.step("Клик по элементу: {element_name}")
    def click_element(self, locator, element_name=""):
        self.logger.info(f"Клик по элементу: {element_name}")
        element = self.find_element(locator, element_name)
        element.click()
        self.logger.info(f"Элемент {element_name} успешно кликнут")

    @allure.step("Ввод текста '{text}' в элемент: {element_name}")
    def enter_text(self, locator, text, element_name=""):
        self.logger.info(f"Ввод текста '{text}' в элемент: {element_name}")
        element = self.find_element(locator, element_name)
        element.clear()
        element.send_keys(text)

    @allure.step("Получение текста элемента: {element_name}")
    def get_text(self, locator, element_name=""):
        self.logger.info(f"Получение текста элемента: {element_name}")
        element = self.find_element(locator, element_name)
        return element.text
