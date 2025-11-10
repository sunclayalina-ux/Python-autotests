from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class Testsi:
    def test_si(self, selenium):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get("https://google.com")
        print("Браузер успешно открыт!")
        driver.quit()