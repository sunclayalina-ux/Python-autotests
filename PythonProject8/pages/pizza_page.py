from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.helpers import parse_price


class PizzaPage(BasePage):
    BORDER_SELECT = (By.XPATH, "//select[@id='board_pack']")
    CHEESE_BORDER_OPTION = (By.CSS_SELECTOR, "#board_pack > option:nth-child(2)")
    PRICE_ELEMENT = (By.CSS_SELECTOR, "div[class='summary entry-summary'] bdi:nth-child(1)")
    ADD_TO_CART_BTN2 = (By.CSS_SELECTOR, "button[value = '421']")
    PIZZA_TITLE = (By.CSS_SELECTOR, ".product_title")
    QUANTITY_INPUT = (By.CSS_SELECTOR, ".quantity input")
    #CHEESE_BORDER_OPTION = (By.CSS_SELECTOR, option[value = 'cheese']
    #.single_add_to_cart_button

    def __init__(self, driver):
        super().__init__(driver)

    def select_cheese_border(self):
        self.select_option_by_text(*self.BORDER_SELECT, "Сырный - 55.00 р.")


    def get_all_border_options(self):
        try:
            select_element = self.find_element(*self.BORDER_SELECT)
            options = select_element.find_elements(By.TAG_NAME, "Сырный - 55.00 р.")
            options_text = [option.text for option in options]
            return options_text
        except Exception as e:
            print(f"Ошибка при получении опций: {e}")
            return []


    def get_pizza_price(self) -> float:
        from utils.helpers import parse_price
        price_text = self.get_text(*self.PRICE_ELEMENT)
        return parse_price(price_text)

    def get_cart_total(self) -> float:
        try:
            total_text = self.get_text(*self.PRICE_ELEMENT)
            return parse_price(total_text)
        except:
            return 0.0

    def add_to_cart(self, index: int = 0):
        elements = self.find_elements(*self.ADD_TO_CART_BTN2)
        if index < len(elements):
            self.click(*self.ADD_TO_CART_BTN2)

    def set_quantity(self, quantity: int):
        element = self.find_element(*self.QUANTITY_INPUT)
        element.clear()
        element.send_keys(str(quantity))

    def is_element_present(self, param):
        pass
