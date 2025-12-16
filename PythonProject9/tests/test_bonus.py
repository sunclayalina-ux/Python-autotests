import allure
import pytest
from base.base_test import BaseTest


@pytest.mark.parametrize(
    "name, phone, expected_message",
    [
        ("Лея", "+74951111111", "Ваша карта оформлена!"),
    ],
    ids=[
        "valid_data",
    ],
)
@allure.feature("Бонусная программа")
@pytest.mark.bonus
class TestBonusPage(BaseTest):
    @allure.story("Пользователь оформляет бонусную программу")
    @allure.description(
        "Тест проверяет заполнение полей в форме подключения к бонусной программе И сравнивает сообщение"
    )
    @allure.title("Бонусная программа")
    def test_add_bonus_data(self, name, phone, expected_message):
        self.bonus_page.open()
        self.bonus_page.fill_bonus_data(name, phone)

        if expected_message == "Ваша карта оформлена!":
            self.bonus_page.is_success_message(expected_message)
        else:
            self.bonus_page.is_success_message(expected_message)
