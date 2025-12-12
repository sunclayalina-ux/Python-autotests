import time
import allure
import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


logger = logging.getLogger(__name__)


@allure.feature("Детали пиццы")
class Test3:
    @allure.title("Добавление пиццы с дополнительной опцией 'Выбор борта для пиццы' на странице описания")
    @allure.description(
        """
        Шаги:
        1. Выбрать в слайдере любую пиццу и нажать на изображение
        2. На странице описания пиццы выбрать опцию "Выбор борта для пиццы", выбрать "Сырный"
        3. Нажать кнопку «В корзину»
        4. Проверить изменение цены
        """)

    def test_add_pizza_with_cheese(self, main_page, pizza_page, selenium):
        main_page.hover_pizza_card(0)
        main_page.click_pizza_image(0)
        time.sleep(2)

        initial_total2 = main_page.get_cart_total()
        print(f"Начальная сумма корзины: {initial_total2}")
        initial_price = pizza_page.get_pizza_price()
        print(f"Начальная цена пиццы: {initial_price}")

        all_options = pizza_page.get_all_border_options()
        print(f"Доступные опции: {all_options}")
        pizza_page.select_cheese_border()
        time.sleep(5)

        new_price = pizza_page.get_pizza_price()
        print(f"Новая цена пиццы: {new_price}")
        assert new_price > initial_price, f"Сумма корзины не увеличилась: {new_price} <= {initial_price}"
        time.sleep(2)
        pizza_page.add_to_cart(0)
        time.sleep(2)
        new_total2 = main_page.get_cart_total()
        print(f"Новая сумма корзины: {new_total2}")
        assert new_total2 > initial_total2, f"Сумма корзины не увеличилась: {new_total2} <= {initial_total2}"
        pass
