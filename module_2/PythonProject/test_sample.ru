from selenium import webdriver
from selenium.webdriver.chrome.service
import Service
from webdriver_manager.Chrome
import ChromeDriverManager

def test_crome_title():
    service =
Service(ChromeDriverManager().install())
    driver =
webdriver.Chrome(service=service)

    driver.get("https://www.google.com")
    assert "Google" in driver.title driver.quit()