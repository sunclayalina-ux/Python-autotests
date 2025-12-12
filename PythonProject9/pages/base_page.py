from utils.logger import setup_logger
import allure
from playwright.sync_api import Page, expect
import pytest
import time
import logging
import re
import pytest
import allure


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = setup_logger(self.__class__.__name__)
        self.base_url = "https://pizzeria.skillbox.cc"

    @allure.step("Поиск элемента: {locator}")
    def find_element(self, locator, element_name=""):
        self.logger.info(f"Поиск элемента: {element_name} - {locator}")
        return self.page.locator(locator)

    @allure.step("Клик по элементу: {element_name}")
    def click_element(self, locator, element_name=""):
        self.logger.info(f"Клик по элементу: {element_name}")
        element = self.find_element(locator, element_name)
        element.click()
        self.logger.info(f"Элемент {element_name} успешно кликнут")



    def navigate(self, url: str = ""):
        full_url = f"{self.base_url}/{url.lstrip('/')}"
        self.logger.info(f"Navigating to: {full_url}")
        self.page.goto(full_url)

    def wait_for_selector(self, selector: str, timeout: int = 10000):
        self.logger.debug(f"Waiting for selector: {selector}")
        return self.page.wait_for_selector(selector, timeout=timeout)

    def click(self, selector: str):
        self.logger.info(f"Clicking on: {selector}")
        self.page.click(selector)

    def fill(self, selector: str, value: str):
        self.logger.info(f"Filling {selector} with: {value}")
        self.page.fill(selector, value)

    def hover(self, selector: str):
        self.logger.info(f"Hovering over: {selector}")
        self.page.hover(selector)
