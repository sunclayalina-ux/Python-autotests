import ec
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import pytest
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import allure
import logging
from utils.helpers import parse_price
import time



class MainPage(BasePage):
    #PIZZA_CARD = (By.CSS_SELECTOR, '[data-product_id="425"]')
    PIZZA_CARD2 = (By.XPATH, "//li[contains(@class,'slick-slide slick-active')]//a[contains(@title,'Пицца «Ветчина и грибы»')]//img[contains(@class,'attachment-shop_catalog size-shop_catalog wp-post-image')]")
    PIZZA_CARD = (By.XPATH, "//li[contains(@class,'slick-slide slick-active')]//a[@title='Пицца «Рай»']//img[@class='attachment-shop_catalog size-shop_catalog wp-post-image']")
    #PIZZA_CARD = (By.CSS_SELECTOR, ".pizza-slider .product-card")
    # //*[@id="accesspress_store_product-5"]
    PIZZA_1 = (By.CSS_SELECTOR, '[data-product_id="425"]')
    PIZZA_2 = (By.CSS_SELECTOR, '[data-product_id="423"]')
    PIZZA_3 = (By.CSS_SELECTOR, '[data-product_id="421"]')
    PIZZA_4 = (By.CSS_SELECTOR, '[data-product_id="419"]')
    PIZZA_5 = (By.CSS_SELECTOR, '[data-product_id="417"]')


    ADD_TO_CART_BTN = (By.CSS_SELECTOR, '#accesspress_store_product-5 > ul > div > div > li:nth-child(7) > div > a:nth-child(1)')
    #[data-product_id="419"].add_to_cart_button
    #ADD_TO_CART_BTN = (
        #By.CSS_SELECTOR, "#accesspress_store_product-5 > ul > div > div > li:nth-child(7) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart")
    #//button [@name="add-to-cart"]
    #ADD_CART_BUTTON = (By.CSS_SELECTOR, 'a.add_to_cart_button.ajax_add_to_cart')
    PIZZA_IMAGE = (
        By.CSS_SELECTOR,
        "#accesspress_store_product-5 > ul > div > div > li:nth-child(7) > div > a:nth-child(1)")
    PIZZA_IMAGE2 = (
        By.CSS_SELECTOR,
        "//li[contains(@class,'slick-slide slick-active')]//a[contains(@title,'Пицца «Ветчина и грибы»')]//img[contains(@class,'attachment-shop_catalog size-shop_catalog wp-post-image')]")
    CART_COUNTER = (By.CSS_SELECTOR, "a[title = 'View your shopping cart']")
    #//i[@class="fa fa-shopping-cart"]
    CART_TOTAL = (By.CSS_SELECTOR, "tr[class='order-total'] bdi:nth-child(1)")
    SLIDER_NEXT = (By.CSS_SELECTOR, "a[aria-label='next']")
    SLIDER_PREV = (By.CSS_SELECTOR, "a[aria-label='previous']")
    MY_ACCOUNT_BTN = (By.LINK_TEXT, "Мой аккаунт")
    BONUS_PROGRAM_BTN = (By.LINK_TEXT, "Бонусная программа")
    MENU_TAB = (By.LINK_TEXT, "Меню")
    CART_ICON = (By.CSS_SELECTOR, ".cart-contents")

    #CART_COUNTER = (By.XPATH, "//*[@id="mastheads"]/div[2]/div/div[2]/div[1]/a/text()")
    # (ADD_TO_CART_BTN = (By.CSS_SELECTOR, "#accesspress_store_product-5 > ul > div > div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart")
    # accesspress_store_product-5 > ul > div > div > li:nth-child(5) > div > a:nth-child(1)
    # PIZZA_IMAGE = (By.CSS_SELECTOR, ".attachment-woocommerce_thumbnail")
    # cart_counter = (".cart-contents")

    # SLIDER_NEXT = (By.CSS_SELECTOR, ".slider-next")
    # SLIDER_PREV = (By.CSS_SELECTOR, ".slider-prev")
    # my_account_btn = "#menu-item-30 > a"
    # bonus_program_btn = "li[id='menu-item-363'] a")

    PAGE_URL = PIZZERIA_URL = "https://pizzeria.skillbox.cc/"
    FIRST_PIZZA_ADD_BUTTON = (By.XPATH, "(//a[@data-product_id='421'])[2]")
    SECOND_PIZZA_ADD_BUTTON = (By.XPATH, "(//a[@data-product_id='419'])[2]")
    #LEFT_SLIDER_BUTTON = (By.XPATH, "(//a[@aria-label='previous'])")
    #RIGHT_SLIDER_BUTTON = (By.XPATH, "(//a[@aria-label='next'])")
    #PIZZA_INFO = (By.XPATH, "(//img[contains(@src, 'pexels-natasha-filippovskaya')])[2]")
    BROAD_SELECT = ("id", "board_pack")
    ADD_TO_CART_BUTTON = (By.XPATH, "//button[@name='add-to-cart']")

    # https://pizzeria.skillbox.cc/product/%d0%bF%d0%b8%d1%86%d1%86%d0%b0-4-%d0%b2-1/'


    def __init__(self, selenium: WebDriver):
        super().__init__(selenium)
        self.driver = None

    def debug_find_pizzas(self):
            """Метод для отладки - найти все возможные пиццы"""
            # Попробуем разные селекторы
            selectors = ["[data-product_id]", "(//a[@data-product_id='421'])[2]",
                         "Рай", '[data-product_id="425"]',
                         "#accesspress_store_product-5 > ul > div > div > li:nth-child(7) > div > a:nth-child(1)",
                         '[data-product_id="421"].add_to_cart_button', ".pizza-slider .product-card",
                         "//li[contains(@class,'slick-slide slick-active')]//a[contains(@title,'Пицца «Рай»')]//img[contains(@class,'attachment-shop_catalog size-shop_catalog wp-post-image')]"
            ]

            for selector in selectors:
                elements = self.find_elements(By.CSS_SELECTOR, selector)
            print(f"Селектор '{selector}': найдено {len(elements)} элементов")
            if elements:
                for i, el in enumerate(elements[:3]):  # первые 3 элемента
                    print(f" {i}: {el.get_attribute('outerHTML')[:100]}...")

    def hover_pizza_by_id(self, product_id):
        locator = (By.CSS_SELECTOR, f"[data-product_id='{product_id}']")
        element = self.find_element(*locator)
        self.actions.move_to_element(element).perform()
        return element


    def hover_pizza_card(self, index):
        element = self.find_element(*self.PIZZA_CARD)
        if index < len(element):
            self.hover(*self.PIZZA_CARD)


    def hover_pizza_card2(self, index):
        element = self.find_element(*self.PIZZA_CARD2)
        if index < len(element):
            self.hover(*self.PIZZA_CARD2)

    @allure.step("Добавление первой пиццы в корзину")
    def add_first_pizza_to_cart(self, selenium, logger=None):
        add_button = self.wait.until(
            ec.presence_of_element_located(self.FIRST_PIZZA_ADD_BUTTON)
        )
        actions = ActionChains(self.selenium)
        time.sleep(2)
        actions.move_to_element(add_button).click().perform()
        logger.info("Первая пицца добавлена в корзину.")
        time.sleep(2)




    def hover_any_pizza_card(self):
        element = self.find_element(*self.PIZZA_CARD)
        self.actions.move_to_element(element).perform()
        self.logger.info("Наведение курсора на пиццу")
        return element

#######

    def is_add_to_cart_visible(self, index: int = 0) -> bool:
        elements = self.find_elements(*self.ADD_TO_CART_BTN)
        time.sleep(10)
        return WebDriverWait(self.driver, 10).until(
        EC.visibility_of_element_located(self.ADD_TO_CART_BTN)
        )


    #def add_pizza_to_cart(self, index: int = 0):
        #element = self.find_element(*self.ADD_TO_CART_BTN)
        #element.click()

    def add_pizza_to_cart(self, index: int = 0):
        add_to_cart_buttons = self.find_elements(*self.ADD_TO_CART_BTN)  # Возвращает список
        if index < len(add_to_cart_buttons):
            add_to_cart_buttons[index].click()
        else:
            raise IndexError(f"Индекс {index} выходит за пределы списка кнопок (всего {len(add_to_cart_buttons)})")


    def click_pizza_image(self, index: int = 0):
        elements = self.find_elements(*self.PIZZA_IMAGE)
        if index < len(elements):
            elements[index].click()


    def click_pizza_image2(self, index: int = 0):
        elements = self.find_elements(*self.PIZZA_IMAGE2)
        if index < len(elements):
            elements[index].click()


    def get_cart_total(self) -> float:
        try:
            total_text = self.get_text(*self.CART_COUNTER)
            return parse_price(total_text)
        except:
            return 0.0


    def navigate_slider_next(self):
        self.click(*self.SLIDER_NEXT)


    def navigate_slider_prev(self):
        self.click(*self.SLIDER_PREV)


    def go_to_my_account(self):
        self.click(*self.MY_ACCOUNT_BTN)


    def go_to_bonus_program(self):
        self.click(*self.BONUS_PROGRAM_BTN)


    def go_to_menu(self):
        self.click(*self.MENU_TAB)


    def go_to_cart(self):
        self.click(*self.CART_ICON)

    def get_cart_count(self) -> int:
        try:
            count_text = self.get_text(*self.CART_COUNTER)
            return int(count_text) if count_text else 0
        except:
            return 0
