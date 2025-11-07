from utils.logger import setup_logger
import allure
import pytest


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
