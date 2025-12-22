import allure
import pytest
from selenium import webdriver
from selenium.webdriver.ie.webdriver import WebDriver
from base.base_test import BaseTest
from configuration.faker_data import FakerData as faker
from constants import customer_data, PROMOCODE_1, PROMOCODE_2
import time


@allure.feature("Процесс оформления заказа")
@pytest.mark.base_test
class TestOrderProcess(BaseTest):
    @allure.story("Пользователь оформляет заказ на пиццу и десерты")
    @allure.description(
        "Тест проверяет весь процесс оформления заказа, включая выбор пиццы, десертов, регистрацию и оформление заказа."
    )
    @allure.title("Пользователь оформляет заказ")
    def test_order_process(self):
        self.main_page.open()
        self.main_page.add_first_pizza_to_cart()
        for _ in range(3):
            self.main_page.right_slider_click()
        for _ in range(1):
            self.main_page.left_slider_click()
        self.main_page.pizza_info()
        self.main_page.broad_pack_search("Сырный")
        self.main_page.add_to_cart_with_boarder()
        time.sleep(4)
        self.cart_page.open()
        time.sleep(4)
        print(f"Текущий URL: {self.driver.current_url}")
        print(f"Текущий заголовок: {self.driver.title}")
        time.sleep(2)
        first_pizza = self.cart_page.test_pizza_in_cart(
            pizza_name="Как у бабушки", boarder_name=None
        )
        assert first_pizza[2] == "1"
        time.sleep(2)
        second_pizza = self.cart_page.test_pizza_in_cart(
            pizza_name="4 в", boarder_name="Сырный"
        )

        assert second_pizza[2] == "1"
        time.sleep(2)
        self.cart_page.update_quanity(pizza_name="Как у бабушки", quantity_value=3)
        time.sleep(4)
        self.cart_page.confirm_card_update()
        self.cart_page.delete_pizza_from_cart(pizza_name="4 в")
        self.desert_page.open()
        self.desert_page.add_desert_to_cart(desert_name="Булочка")
        self.cart_page.open()
        self.cart_page.move_to_payment()
        self.my_account_page.open()
        self.my_account_page.click_register_button()
        time.sleep(5)
        self.register_page.register_user(
            username=faker.username, email=faker.email, password=faker.password
        )
        time.sleep(5)
        self.my_account_page.open()
        self.cart_page.open()
        total_price = self.cart_page.get_total_price()
        self.cart_page.move_to_payment()
        time.sleep(5)
        self.order_page.fill_user_data(
            customer_data["first_name"],
            customer_data["last_name"],
            customer_data["address"],
            customer_data["city"],
            customer_data["state"],
            customer_data["postcode"],
            customer_data["phone"],
        )

        self.order_page.insert_delivery_data()
        self.order_page.bank_payment()
        self.order_page.agree_checkbox_click()
        self.order_page.submit_order()
        self.order_page.assertion_order(
            message="Спасибо! Ваш заказ был получен.",
            money=total_price,
            first_name=f'{customer_data["first_name"]} {customer_data["last_name"]}',
            address=customer_data["address"],
            city=customer_data["city"],
            index=customer_data["postcode"],
            phone=customer_data["phone"],
        )


@pytest.mark.additional_tests
class TestAdditional(BaseTest):

    @allure.story("Проверка интерактивности карточек пиццы")
    @allure.title("Наведение курсора на карточку пиццы")
    def test_hover_pizza_card(self):
        self.main_page.open()
        time.sleep(2)
        pizza_card = self.main_page.hover_first_pizza_card()
        add_button = self.main_page.is_add_to_cart_button_visible_on_card(pizza_card)

        if not add_button:
            self.main_page.click_pizza_image()
            time.sleep(2)

            add_button = self.main_page.is_add_to_cart_button_visible()
            if not add_button:
                pytest.fail("Кнопка 'В КОРЗИНУ' не отображается даже после открытия деталей")

        assert "В КОРЗИНУ" in add_button.text, f"Текст кнопки: '{add_button.text}' не содержит 'В КОРЗИНУ'"
        pass

    @allure.story("Навигация по деталям товара")
    @allure.title("Переход на страницу детального описания пиццы")
    def test_go_to_pizza_details(self):
        self.main_page.open()
        time.sleep(2)
        self.main_page.click_pizza_image()
        time.sleep(2)
        current_url = self.driver.current_url.lower()
        if "product" in current_url or "pizza" in current_url:
            assert True, "Успешно перешли на страницу пиццы"
            return

        if self.main_page.is_pizza_details_visible():
            self.main_page.click_pizza_details()
            time.sleep(1)
            assert "product" in self.driver.current_url.lower() or "pizza" in self.driver.current_url.lower(), "Не перешли на страницу пиццы"
        else:
            pytest.fail("Детали пиццы не отображаются")
        pass

    @allure.story("Работа с корзиной")
    @allure.title("Изменение количества товара стрелками")
    def test_change_quantity_with_arrows(self):
        self.main_page.open()
        self.main_page.add_first_pizza_to_cart()
        self.cart_page.open()
        initial_total = self.cart_page.get_cart_total()
        new_quantity = self.cart_page.change_quantity_with_arrows(
            product_name="Как у бабушки",
            quantity_value="2"
        )
        self.cart_page.confirm_card_update()
        time.sleep(2)
        assert new_quantity == 2, f"Количество не изменилось на 2. Текущее: {new_quantity}"
        total_after = self.cart_page.get_total_price()
        assert total_after > initial_total, f"Сумма не изменилась: было {initial_total}, стало {total_after}"
        pass

    @allure.story("Фильтрация товаров")
    @allure.title("Выбор десертов через фильтр по цене")
    def test_filter_desserts_by_price(self):
        self.menu_page.open()
        self.menu_page.open_menu()
        time.sleep(2)
        self.menu_page.select_desserts_section()
        time.sleep(2)
        self.menu_page.set_max_price_filter(130)
        self.menu_page.apply_filters()
        desserts = self.menu_page.get_filtered_desserts()
        for dessert in desserts:
            max_price = float(dessert['price'].replace("₽", "").replace(",", ".").strip())
            assert max_price <= 130, f"Десерт {dessert['name']} дороже 130 руб"

        self.menu_page.add_dessert_to_cart()
        pass

    @allure.story("Оформление заказа")
    @allure.title("Выбор даты доставки 'завтра'")
    def test_select_tomorrow_delivery(self):
        self.main_page.open()
        self.main_page.add_first_pizza_to_cart()
        self.cart_page.open()
        self.cart_page.move_to_payment()
        self.my_account_page.open()
        self.my_account_page.click_register_button()
        time.sleep(5)
        self.register_page.register_user(
            username=faker.username, email=faker.email, password=faker.password
        )
        time.sleep(5)
        self.my_account_page.open()
        time.sleep(3)
        self.cart_page.open()
        self.cart_page.move_to_payment()
        self.order_page.fill_user_data(
            customer_data["first_name"],
            customer_data["last_name"],
            customer_data["address"],
            customer_data["city"],
            customer_data["state"],
            customer_data["postcode"],
            customer_data["phone"],
        )
        time.sleep(10)
        self.order_page.select_tomorrow_delivery_date()
        time.sleep(10)

        self.order_page.delivery_payment()
        self.order_page.agree_checkbox_click()
        self.order_page.submit_order()
        pass
