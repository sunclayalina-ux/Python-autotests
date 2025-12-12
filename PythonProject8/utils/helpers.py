from utils.logger import setup_logger
import allure
import pytest
import random
import string
import time
from typing import Tuple, Optional
from datetime import datetime, timedelta
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def setup_helper_logger():
    return setup_logger('helpers')


@allure.step("Ожидание загрузки страницы")
def wait_for_page_load(selenium, timeout=10):
    logger = setup_helper_logger()
    logger.info("Ожидание загрузки страницы")
    try:
        selenium.implicitly_wait(timeout)
        logger.info("Страница успешно загружена")
        return True
    except Exception as e:
        logger.error(f"Ошибка при загрузке страницы: {e}")
        return False


@allure.step("Проверка наличия элемента на странице")
def is_element_present(selenium, locator, element_name=""):
    logger = setup_helper_logger()
    logger.info(f"Проверка наличия элемента: {element_name}")
    try:
        selenium.find_element(*locator)
        logger.info(f"Элемент '{element_name}' присутствует на странице")
        return True
    except Exception:
        logger.warning(f"Элемент '{element_name}' отсутствует на странице")
        return False


def generate_random_email() -> str:
    username = ''.join(random.choices(string.ascii_lowercase, k=8))
    domain = ''.join(random.choices(string.ascii_lowercase, k=6))
    return f"{username}@{domain}.com"


def generate_random_password(length: int = 20) -> str:
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choices(chars, k=length))


def generate_random_phone() -> str:
    return '+7' + ''.join(random.choices(string.digits, k=10))


def parse_price(price_text: str) -> float:
    import re
    numbers = re.findall(r"[\d.,]+", price_text)
    if numbers:
        return float(numbers[0].replace(',', '.'))
    return 0.0


def get_tomorrow_date() -> str:
    tomorrow = datetime.now() + timedelta(days=1)
    return tomorrow.strftime("%d.%m.%Y")


def wait_for_element(selenium, by, value, timeout: int = 10):
    try:
        element = WebDriverWait(selenium, timeout).until(
        EC.presence_of_element_located((by, value))
        )
        return element
    except:
        return None
