import pytest
from selenium import webdriver
from selenium.webdriver.common import action_chains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

@pytest.fixture
def set_up_browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

class TestSkillbox2:
    def test_filter_skillbox2(self, set_up_browser):
        driver = set_up_browser
        driver.get("https://skillbox.ru/code/")
        driver.find_element(By.XPATH, "//label[contains(., 'Профессия')]").click()
        left_slider = driver.find_element(By.XPATH, "(//div[@role='slider'])[1]")
        actions = ActionChains(driver)
        actions.drag_and_drop_by_offset(left_slider, 100, 0).perform()
        right_slider = driver.find_element(By.XPATH, "(//div[@role='slider'])[2]")
        actions = ActionChains(driver)
        actions.drag_and_drop_by_offset(right_slider, xoffset=-66, yoffset=0).perform()
        action_chains.release()
        time.sleep(5)
        driver.find_element(By.XPATH, "//span[@class='filter-checkboxes-list__value'][contains(text(),'1С')]").click()
        time.sleep(5)
        self.verify_expected_courses(driver)

    def verify_expected_courses(self, driver):
        expected_courses = [
            "1С",
            "Программист"
        ]
        course_cards = driver.find_elements(By.XPATH, "//article//div[1]//a[1]")
        found_courses = []
        for card in course_cards:
            course_name = card.text.strip()
            found_courses.append(course_name)
            print(f"Найден курс: {course_name}")
        assert len(found_courses) > 0, "Не найдено ни одного курса"
        missing_courses = []
        for expected_course in expected_courses:
            found = False
            for found_course in found_courses:
                if expected_course.lower() in found_course.lower():
                    found = True
                    break
            if not found:
                missing_courses.append(expected_course)

        assert len(missing_courses) == 0, (
            f"Не найдены курсы: {missing_courses}\n"
            f"Найденные курсы: {found_courses}"
        )

        print(f"✓ Проверка пройдена!")
        print(f"✓ Всего найдено курсов: {len(found_courses)}")
        pass