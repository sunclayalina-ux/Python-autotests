from utils.logger import setup_logger
import allure
import pytest
import time
import logging
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError
import re
import random
import string
from typing import Tuple


def setup_helper_logger():
    return setup_logger('helpers')


@allure.step("Ожидание загрузки страницы")
def wait_for_page_load(page: Page, timeout=10000):
    logger = setup_helper_logger()
    logger.info("Ожидание загрузки страницы")
    try:
        page.wait_for_load_state('load', timeout=timeout)
        logger.info("Страница успешно загружена")
        return True
    except Exception as e:
        logger.error(f"Ошибка при загрузке страницы: {e}")
        return False


@allure.step("Проверка наличия элемента на странице")
def is_element_present(page: Page, locator, element_name="", timeout=5000):
    logger = setup_helper_logger()
    logger.info(f"Проверка наличия элемента: {element_name}")
    try:
        page.locator(locator).first.wait_for(state="visible", timeout=timeout)
        logger.info(f"Элемент '{element_name}' присутствует на странице")
        return True
    except PlaywrightTimeoutError:
        logger.warning(f"Элемент '{element_name}' отсутствует на странице (таймаут)")
        return False
    except Exception as e:
        logger.warning(f"Элемент '{element_name}' отсутствует на странице: {e}")
        return False


@allure.step("Ожидание исчезновения элемента")
def wait_for_element_to_disappear(page: Page, locator, element_name="", timeout=5000):
    logger = setup_helper_logger()
    logger.info(f"Ожидание исчезновения элемента: {element_name}")
    try:
        page.locator(locator).first.wait_for(state="hidden", timeout=timeout)
        logger.info(f"Элемент '{element_name}' исчез")
        return True
    except Exception as e:
        logger.warning(f"Элемент '{element_name}' не исчез в течение таймаута: {e}")
        return False


@allure.step("Клик по элементу")
def click_element(page: Page, locator, element_name="", timeout=5000):
    logger = setup_helper_logger()
    logger.info(f"Клик по элементу: {element_name}")
    try:
        page.locator(locator).first.click(timeout=timeout)
        logger.info(f"Успешный клик по элементу '{element_name}'")
        return True
    except Exception as e:
        logger.error(f"Ошибка при клике по элементу '{element_name}': {e}")
        return False


@allure.step("Ввод текста в поле")
def fill_field(page: Page, locator, text, element_name="", timeout=5000):
    logger = setup_helper_logger()
    logger.info(f"Ввод текста в поле: {element_name}")
    try:
        page.locator(locator).first.fill(text, timeout=timeout)
        logger.info(f"Успешный ввод текста в поле '{element_name}'")
        return True
    except Exception as e:
        logger.error(f"Ошибка при вводе текста в поле '{element_name}': {e}")
        return False


@allure.step("Получение текста элемента")
def get_element_text(page: Page, locator, element_name="", timeout=5000):
    logger = setup_helper_logger()
    logger.info(f"Получение текста элемента: {element_name}")
    try:
        text = page.locator(locator).first.text_content(timeout=timeout)
        logger.info(f"Текст элемента '{element_name}': {text}")
        return text
    except Exception as e:
        logger.error(f"Ошибка при получении текста элемента '{element_name}': {e}")
        return None


@allure.step("Проверка видимости элемента")
def is_element_visible(page: Page, locator, element_name="", timeout=5000):
    logger = setup_helper_logger()
    logger.info(f"Проверка видимости элемента: {element_name}")
    try:
        is_visible = page.locator(locator).first.is_visible(timeout=timeout)
        status = "видим" if is_visible else "не видим"
        logger.info(f"Элемент '{element_name}' {status}")
        return is_visible
    except Exception as e:
        logger.warning(f"Ошибка при проверке видимости элемента '{element_name}': {e}")
        return False


def generate_random_email() -> str:
    username = ''.join(random.choices(string.ascii_lowercase, k=8))
    domain = ''.join(random.choices(string.ascii_lowercase, k=6))
    return f"{username}@{domain}.com"


def generate_random_password(length: int = 20) -> str:
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choices(chars, k=length))


def generate_random_phone() -> str:
    return '+7' + ''.join(random.choices(string.digits, k=10))


def parse_price(price_text: str) -> float:
    return float(price_text.replace('₽', '').replace(',', '.').strip())
