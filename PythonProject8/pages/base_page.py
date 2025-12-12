#from asyncio import timeout
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.logger import setup_logger
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


class BasePage:
    def __init__(self, selenium: WebDriver):
        self.selenium = selenium
        self.wait = WebDriverWait(selenium, 10)
        self.actions = ActionChains(selenium)
        self.logger = setup_logger(self.__class__.__name__)
        self.base_url = "https://pizzeria.skillbox.cc"

    @allure.step("Открытие страницы")
    def open(self, url: str = ""):
        full_url = f"{self.base_url}/{url.lstrip('/')}"
        self.logger.info(f"Открытие страницы: {full_url}")
        self.selenium.get(full_url)

    @allure.step("Поиск элемента")
    def find_element(self, by: By, value: str, timeout=None):
        self.logger.debug(f"Поиск элемента: {by} = {value}")
        if timeout is not None:
            wait = WebDriverWait(self.selenium, timeout)
        else:
            wait =self.wait
            self.logger.error(f"Элемент не найден: {by} = {value}")
        return self.wait.until(EC.presence_of_all_elements_located((by, value)))

        #try:
            #wait = WebDriverWait(self.selenium, timeout)
            #return self.wait.until(EC.presence_of_element_located((by, value)))
        #except TimeoutException:
        #self.logger.error(f"Элемент не найден: {by} = {value}")
        #return []


    @allure.step("Поиск нескольких элементов")
    def find_elements(self, by: By, value, timeout=None):
        self.logger.debug(f"Поиск нескольких элементов: {by} = {value}")
        if timeout is not None:
            wait = WebDriverWait(self.selenium, timeout)
        else:
            wait =self.wait
            self.logger.error(f"Элементы не найдены: {by} = {value}")
        return self.wait.until(EC.presence_of_all_elements_located((by, value)))


    @allure.step("Клик по элементу")
    def click(self, by: By, value: str, timeout: int = 10):
        self.logger.info(f"Клик по элементу: {by} = {value}")
        element = self.find_element(by, value, timeout)
        element.click()

    @allure.step("Заполнение поля")
    def fill(self, by: By, value: str, text: str):
        self.logger.info(f"Заполнение поля {by}={value} с: {text}")
        element = self.find_element(by, value)
        element.clear()
        element.send_keys(text)

    @allure.step("Наведение курсора на элемент")
    def hover(self, by: By, value: str):
        element = self.find_element(by, value)
        self.logger.info(f"Наведение курсора на элемент: {by} = {value}")
        self.actions.move_to_element(element).perform()
        return element


    @allure.step("Проверка видимости элемента")
    def is_visible(self, by: By, value: str, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.selenium, timeout).until(
            EC.visibility_of_element_located((by, value))
            )
            return True
        except TimeoutException:
            return False

    @allure.step("Получение текста элемента")
    def get_text(self, by: By, value: str) -> str:
        element = self.find_element(by, value)
        return element.text.strip()


    @allure.step("Выбор опции в выпадающем списке по значению")
    def select_option_by_value(self, by: By, value: str, option_value: str):
        from selenium.webdriver.support.ui import Select
        element = self.find_element(by, value)
        select = Select(element)
        select.select_by_value(option_value)


    @allure.step("Выбор опции в выпадающем списке по тексту")
    def select_option_by_text(self, by, locator, option_text):
        try:
            select_element = self.find_element(by, locator)

            # Выведите HTML элемента для отладки
            html = select_element.get_attribute('outerHTML')
            print(f"HTML select элемента:\n{html}")

            from selenium.webdriver.support.ui import Select
            select = Select(select_element)

            # Попробуйте найти опцию
            options = select.options
            print(f"Всего опций: {len(options)}")
            for i, option in enumerate(options):
                print(f"Опция {i}: '{option.text}' (value: {option.get_attribute('value')})")

            # Попробуйте выбрать
            select.select_by_visible_text(option_text)

            # Проверьте, что выбралось
            selected_option = select.first_selected_option.text
            print(f"Выбранная опция: '{selected_option}'")
            return True

        except Exception as e:
            print(f"Ошибка при выборе опции '{option_text}': {e}")
            # raise

    @allure.step("Прокрутка к элементу")
    def scroll_to_element(self, by: By, value: str):
        element = self.find_element(by, value)
        self.selenium.execute_script("arguments[0].scrollIntoView(true);", element)
