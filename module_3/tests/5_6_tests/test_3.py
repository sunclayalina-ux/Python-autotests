import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

@pytest.fixture
def set_up_browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

class Testfiltersearch3:
    def test_filters_search3(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://github.com/search/advanced")
        driver.find_element(By.ID, 'search_language').send_keys('Python')
        driver.find_element(By.ID, 'search_stars').send_keys('>20000')
        driver.find_element(By.ID, 'search_filename').send_keys('environment.yml')
        driver.find_element(By.XPATH, '//button[contains(text(), "Search")]').click()
        time.sleep(5)
        repos = driver.find_elements(By.XPATH, './/div[@class="Box-sc-62in7e-0 gwXVXe"]/div')
        for repo in repos:
            try:
                name = repo.find_element(By.XPATH, './/h3[1]/div[contains (@class, text-normal)]').text
                stars_element = repo.find_element(By.XPATH, './/a[contains(@href, "stargazers")]')
                stars_text = stars_element.text
                if 'k' in stars_text:
                    stars = int(float(stars_text.replace('k', '')) * 1000)
                else:
                    stars = int(stars_text.replace(',', ''))
                if stars <= 20000:
                    pytest.fail(f"Репозиторий '{name}' имеет только {stars} звезд")
                print(f"✓ {name}: {stars} звезд")
            except Exception as e:
                print(f"Ошибка при проверке репозитория: {e}")
                continue