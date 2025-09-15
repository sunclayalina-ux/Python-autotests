from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

# Инициализация ChromeDriver с использованием WebDriver Manager
service = ChromeService(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:

# Открытие сайта Skillbox
    driver.get("https://skillbox.ru")

# Получение заголовка страницы
    actual_title = driver.title
    expected_title = "Skillbox" # Ожидаемый заголовок (может потребоваться уточнение)

# Проверка заголовка
    assert expected_title in actual_title, f"Заголовок не совпадает. Ожидалось: '{expected_title}', Получено: '{actual_title}'"
    print("✅ Тест пройден! Заголовок страницы корректен.")

except AssertionError as e:
    print(f"❌ Тест не пройден: {e}")

finally:
# Закрытие браузера
    driver.quit()