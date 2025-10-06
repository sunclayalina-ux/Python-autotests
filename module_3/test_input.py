from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import pytest

class TestInput:
    def pause_test(self):
#"""Метод для паузы теста"""
        print("Тест остановлен для визуальной проверки")
        input("Нажмите Enter для продолжения...")

    def test_search_issues_by_title(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://github.com/microsoft/vscode/issues")

# Ожидание и поиск элемента
        driver.find_element(By.CSS_SELECTOR, "input#repository-label").click()
        driver.find_element(By.CLASS_NAME, "repository-label").send_keys('in:title bug')

        driver.find_element.send_keys(Keys.ENTER)
        time.sleep(3)

        self.pause_test()



