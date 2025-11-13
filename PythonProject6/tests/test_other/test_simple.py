from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest
from selenium import webdriver
import allure
import logging


logger = logging.getLogger(__name__)


@allure.suite("Простой тест на открытие браузера")
class TestSimple:
    @allure.title("Тест открытия Google в браузере")
    def test_simple(self, selenium):
        with allure.step("Инициализация Chrome драйвера"):
            selenium = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        logger.info("Chrome драйвер успешно инициализирован")

        with allure.step("Открытие страницы Google"):
            selenium.get("https://google.com")
        logger.info("Браузер успешно открыл страницу Google")

        with allure.step("Проверка заголовка страницы"):
            title = selenium.title
            assert "Google" in title, f"Ожидался заголовок с 'Google', но получен: {title}"

        with allure.step("Закрытие браузера"):
            selenium.quit()
        logger.info("Браузер успешно закрыт")
