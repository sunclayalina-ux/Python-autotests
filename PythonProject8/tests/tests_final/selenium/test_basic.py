import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import allure
import logging
from utils.helpers import parse_price
from pages.main_page import MainPage


logger = logging.getLogger(__name__)


def test_basic_fixture(selenium_driver, base_url):
    driver = selenium_driver
    driver.get(base_url)
    assert "pizzeria" in driver.title.lower()
    print("Фикстура работает корректно!")
