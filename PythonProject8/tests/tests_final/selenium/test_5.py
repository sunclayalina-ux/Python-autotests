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
import allure
import logging
from pages.main_page import MainPage
from pages.cart_page import CartPage
from pages.pizza_page import PizzaPage


logger = logging.getLogger(__name__)

@allure.feature("Корзина")
class Test5:
    @allure.title("Просмотр и редактирование корзины")
    @allure.description(
        """
        Шаги:
        1. Добавить 2 пиццы в корзину, одна из которых с опцией сырный борт
        2. Перейти в корзину
        3. Проверить наличие всех 2 добавленных пицц, их количество и выбранные опции
        4. Увеличить количество для первой пиццы
        5. Нажать кнопку «Обновить корзину»
        6. Проверить пересчет суммы в корзине.
        
        """)
    def test_view_and_edit_cart1(self, main_page, cart_page):
        main_page.hover_pizza_card(2)
        main_page.add_pizza_to_cart(2)
        main_page.hover_pizza_card2(3)
        main_page.add_pizza_to_cart(3)
        main_page.go_to_cart()
        items_count = cart_page.get_items_count()
        assert items_count >= 2, f"В корзине меньше 2 товаров: {items_count}"
        initial_total = cart_page.get_cart_total()
        cart_page.increase_quantity(0)
        cart_page.update_cart()
        new_total = cart_page.get_cart_total()
        assert new_total > initial_total, f"Сумма не изменилась после увеличения количества: {new_total} <= {initial_total}"
        pass

    def test_view_and_edit_cart(self, main_page, pizza_page, cart_page, selenium):
        main_page.hover_pizza_card(0)
        assert main_page.is_add_to_cart_visible(0)
        initial_total1 = main_page.get_cart_total()
        print(f"Начальная сумма корзины: {initial_total1}")

        main_page.add_pizza_to_cart(0)
        time.sleep(2)
        new_total1 = main_page.get_cart_total()
        print(f"Сумма после добавления первой пиццы: {new_total1}")
        assert new_total1 > initial_total1, f"Сумма корзины не увеличилась: {new_total1} <= {initial_total1}"

        print("\n=== Выполнение логики test_add_pizza_with_cheese ===")
        main_page.hover_pizza_card(1)
        main_page.click_pizza_image(1)

        time.sleep(2)
        initial_total2 = main_page.get_cart_total()
        print(f"Сумма корзины перед добавлением пиццы с сырным бортом: {initial_total2}")

        initial_price = pizza_page.get_pizza_price()
        print(f"Начальная цена пиццы: {initial_price}")

        pizza_page.select_cheese_border()
        time.sleep(2)

        new_price = pizza_page.get_pizza_price()
        print(f"Цена пиццы с сырным бортом: {new_price}")
        assert new_price > initial_price, f"Цена не изменилась после выбора сырного борта: {new_price} <= {initial_price}"

        pizza_page.add_to_cart(0)
        time.sleep(2)

        new_total2 = main_page.get_cart_total()
        print(f"Сумма корзины после добавления пиццы с сырным бортом: {new_total2}")
        assert new_total2 > initial_total2, f"Сумма корзины не увеличилась: {new_total2} <= {initial_total2}"

        # Оригинальная логика test_view_and_edit_cart
        print("\n=== Выполнение оригинальной логики test_view_and_edit_cart ===")
        main_page.go_to_cart()

        items_count = cart_page.get_items_count()
        print(f"Количество товаров в корзине: {items_count}")
        assert items_count >= 2, f"В корзине меньше 2 товаров: {items_count}"

        initial_total3 = cart_page.get_cart_total()
        print(f"Общая сумма корзины: {initial_total3}")

        cart_page.increase_quantity(0)
        cart_page.update_cart()
        time.sleep(2)

        new_total3 = cart_page.get_cart_total()
        print(f"Сумма после увеличения количества: {new_total3}")
        assert new_total3 > initial_total3, f"Сумма не изменилась после увеличения количества: {new_total3} <= {initial_total3}"

        print("\n=== Все проверки пройдены успешно ===")
