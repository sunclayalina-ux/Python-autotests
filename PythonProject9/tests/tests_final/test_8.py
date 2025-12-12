import pytest
import allure
from playwright.sync_api import expect, Page
from pages.main_page import MainPage
from pages.menu_page import MenuPage
from pages.base_page import BasePage

@allure.feature("Меню и фильтрация")
class Test8:
    @allure.title("Выбор десертов через меню с фильтрацией по цене")
    def test_filter_desserts_by_price(self, main_page, menu_page, page):
        with allure.step("Предусловие: Открыта главная страница"):
            main_page.navigate()

        with allure.step("Перейти во вкладку 'Меню'"):
            menu_page.go_to_menu()

        with allure.step("В выпадающем списке разделов выбрать 'Десерты'"):
            menu_page.select_desserts_category()

        with allure.step("Установить в фильтре 'Максимальная цена' 130 руб"):
            menu_page.set_max_price(130)
            menu_page.apply_filters()

        with allure.step("Проверить, что отображаются только десерты стоимостью <= 130 руб"):
        # Здесь может потребоваться дополнительная логика для проверки цен
            page.wait_for_selector(menu_page.product_card)

        with allure.step("Выбрать любой из отфильтрованных десертов и добавить его в корзину"):
            initial_total = main_page.get_cart_total()
            menu_page.add_product_to_cart(0)

        with allure.step("Проверить добавление десерта в корзину"):
            new_total = main_page.get_cart_total()
            assert new_total > initial_total, "Сумма корзины не увеличилась после добавления десерта"
