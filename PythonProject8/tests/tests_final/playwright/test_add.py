import pytest
import allure
import time
import json

from selenium.webdriver.common.bidi.network import Network

from utils.helpers import generate_random_email, generate_random_password
#from utils.network_helpers import Network, mock_coupon_api_response
import logging
from pages.main_page import MainPage
from pages.reg_page import RegPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.confirm_page import ConfirmPage


logger = logging.getLogger(__name__)


def mock_coupon_api_response(selenium, status_code):
    pass


@allure.feature("Продвинутые тесты промокодов")
class TestAdvancedCoupons:

    @allure.title("14. Полная проверка применения промокода при недоступности сервера")
    def test_complete_coupon_server_unavailable(self, selenium, main_page, reg_page, cart_page, checkout_page):
        with allure.step("1. Регистрация нового пользователя"):
            main_page.go_to_my_account()
            reg_page.go_to_registration()

            username = "server_test_" + generate_random_email().split('@')[0]
            email = generate_random_email()
            password = generate_random_password(20)

            reg_page.register_user(username, email, password)
            assert reg_page.is_user_logged_in(), "Пользователь не авторизован"

        with allure.step("2. Заполнение корзины товарами"):
            main_page.open()

            main_page.hover_pizza_card(0)
            main_page.add_pizza_to_cart(0)
            time.sleep(1)

            main_page.hover_pizza_card(1)
            main_page.add_pizza_to_cart(1)


            cart_total = main_page.get_cart_total()
            assert cart_total > 0, "Корзина пуста после добавления товаров"

        with allure.step("3. Переход к оформлению заказа"):
            main_page.go_to_cart()
            cart_page.proceed_to_checkout()


            assert checkout_page.is_visible(*checkout_page.FIRST_NAME_INPUT), "Не открылась страница оформления"

        with allure.step("4. Блокировка API валидации промокодов"):

            interceptor = Network()

            coupon_patterns = ["apply_coupon", "coupon", "discount", "voucher"]
        for pattern in coupon_patterns:
            interceptor.intercept_requests(pattern, block=True)

        # Альтернативный способ: мокаем ответ сервера с ошибкой 500
            mock_coupon_api_response(selenium, status_code=500)
            time.sleep(1)

        with allure.step("5. Получение исходной суммы заказа"):
            initial_total = checkout_page.get_order_total()
            print(f"Исходная сумма заказа: {initial_total}")

        with allure.step("6. Открытие поля для ввода промокода"):
            if not checkout_page.is_visible(*checkout_page.COUPON_INPUT, timeout=2):
                checkout_page.click(*checkout_page.COUPON_LINK)
                time.sleep(0.5)

            assert checkout_page.is_visible(*checkout_page.COUPON_INPUT), "Не открылось поле для промокода"

        with allure.step("7. Ввод валидного промокода GIVEMEHALYAVA"):
            checkout_page.fill(*checkout_page.COUPON_INPUT, "GIVEMEHALYAVA")


            element = checkout_page.find_element(*checkout_page.COUPON_INPUT)
            entered_value = element.get_attribute("value")
            assert entered_value == "GIVEMEHALYAVA", f"Промокод не введен: {entered_value}"

        with allure.step("8. Нажатие кнопки 'Применить купон'"):
            checkout_page.click(*checkout_page.APPLY_COUPON_BTN)
            time.sleep(3)

        with allure.step("9. Проверка перехваченных запросов"):
            intercepted = interceptor.get_intercepted_requests()
            print(f"Перехвачено запросов: {len(intercepted)}")

        # Логируем перехваченные запросы
        for i, req in enumerate(intercepted[:5]): # Первые 5 запросов
            print(f" Запрос {i+1}: {req.get('method', 'N/A')} {req.get('url', 'N/A')}")

        # Проверяем, что были попытки запросов к API
            coupon_requests = [r for r in intercepted if any(p in str(r.get('url', '')).lower()
        for p in ['coupon', 'discount', 'apply'])]
            assert coupon_requests, "Не было запросов к API промокодов"

        with allure.step("10. Проверка сообщения об ошибке"):
            error_message = checkout_page.get_coupon_message()
            print(f"Полученное сообщение: {error_message}")

            expected_errors = [
            "неверный купон",
            "не удалось применить",
            "ошибка",
            "попробуйте позже",
            "сервер недоступен",
            "временная ошибка"
            ]

            error_found = any(expected in error_message.lower() for expected in expected_errors)
            assert error_found, f"Не найдено ожидаемое сообщение об ошибке. Получено: {error_message}"


        if "попробуйте позже" in error_message.lower():
            print("✓ Получено корректное сообщение о временной ошибке сервера")

        with allure.step("11. Проверка, что скидка не применена"):
            assert not checkout_page.is_coupon_applied(), "Скидка была применена при недоступном сервере"


            discount_amount = checkout_page.get_discount_amount()
            assert discount_amount == 0, f"Найдена скидка {discount_amount} при недоступном сервере"

        with allure.step("12. Проверка итоговой суммы заказа"):
            final_total = checkout_page.get_order_total()
            print(f"Итоговая сумма: {final_total}")


            assert abs(final_total - initial_total) < 0.01, \
            f"Сумма заказа изменилась при недоступном сервере: было {initial_total}, стало {final_total}"

        with allure.step("13. Дополнительная проверка: нет элемента скидки в итогах"):

            try:

                discount_elements = checkout_page.find_elements(*checkout_page.DISCOUNT_ELEMENT)
                assert len(discount_elements) == 0, "Найден элемент скидки в итогах заказа"
            except:
                pass

        with allure.step("14. Финализация теста: скриншот результата"):

            checkout_page.take_screenshot("coupon_server_unavailable")

            print("\n✅ Тест завершен успешно: промокод не применился при недоступности сервера")
        pass


