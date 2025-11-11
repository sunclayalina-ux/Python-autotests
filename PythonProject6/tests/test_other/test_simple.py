from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest
from selenium import webdriver
import allure

class Testsimple:
    def test_simlpe(self, selenium):
        selenium = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        selenium.get("https://google.com")
        print("Браузер успешно открыт!")
        selenium.quit()
