import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.base_page import BasePage

class Test2:
    @allure.title("Переход к детальному описанию пиццы")
    def test_go_to_pizza_details(self, main_page, page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Нажать на изображение пиццы в слайдере"):
            main_page.click_pizza_image(0)

        with allure.step("Проверить переход на страницу с детальным описанием выбранной пиццы"):
            expect(page).to_have_url("https://pizzeria.skillbox.cc/product/%d0%bf%d0%b8%d1%86%d1%86%d0%b0-4-%d0%b2-1/")
            expect(page.locator("h1")).to_be_visible()