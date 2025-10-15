from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Простой тест - просто открыть браузер. Проверка работоспособности системы.
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://google.com")
print("Браузер успешно открыт!")
driver.quit()