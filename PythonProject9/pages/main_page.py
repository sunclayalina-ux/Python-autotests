import logging
import time
import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from base.base_page import BasePage
from configuration.links import Links


logger = logging.getLogger(__name__)


class MainPage(BasePage):
    PAGE_URL = Links.PIZZERIA_URL
    FIRST_PIZZA_ADD_BUTTON = ("xpath", "(//a[@data-product_id='423'])[2]")
    SECOND_PIZZA_ADD_BUTTON = ("xpath", "(//a[@data-product_id='425'])[2]")
    LEFT_SLIDER_BUTTON = ("xpath", "(//a[@aria-label='previous'])")
    RIGHT_SLIDER_BUTTON = ("xpath", "(//a[@aria-label='next'])")
    PIZZA_INFO = ("xpath", "(//img[contains(@src, 'pexels-natasha-filippovskaya')])[2]")
    BROAD_SELECT = ("id", "board_pack")
    ADD_TO_CART_BUTTON = (By.XPATH, "//button[@name='add-to-cart']")  # вкарточке
    PIZZA_IMAGE = ("xpath", "//li[contains(@class,'slick-slide slick-active')]//a[contains(@title,'Пицца «4 в 1»')]")
    ADD_TO_CART_BTN = ("xpath", ".//a[contains(@class, 'add_to_cart_button')]")
    PIZZA_VIZ = ("xpath", "//li[contains(@class,'slick-slide slick-active')]//a[contains(@title,'Пицца «4 в 1»')]//img[contains(@class,'attachment-shop_catalog size-shop_catalog wp-post-image')]")

    @allure.step("Проверка заголовка страницы")
    def is_title_correct(self):
        assert BasePage.get_page_title(self) == "Pizzeria — Пиццерия"
        logger.info("Проверка заголовка страницы выполнена.")

    @allure.step("Добавление первой пиццы в корзину")
    def add_first_pizza_to_cart(self):
        add_button = self.wait.until(
            ec.presence_of_element_located(self.FIRST_PIZZA_ADD_BUTTON)
        )
        actions = ActionChains(self.driver)
        time.sleep(2)
        actions.move_to_element(add_button).click().perform()
        logger.info("Первая пицца добавлена в корзину.")
        time.sleep(2)

    @allure.step("Добавление второй пиццы в корзину")
    def add_second_pizza_to_cart(self):
        add_button = self.wait.until(
            ec.presence_of_element_located(self.SECOND_PIZZA_ADD_BUTTON)
        )
        actions = ActionChains(self.driver)
        actions.move_to_element(add_button).click().perform()
        logger.info("Вторая пицца добавлена в корзину.")

    @allure.step("Перемещение слайдера влево")
    def left_slider_click(self):
        logger.info("Ожидание появления элемента для слайдера влево.")
        left_slider = self.wait.until(
            ec.visibility_of_element_located(self.LEFT_SLIDER_BUTTON)
        )
        logger.info("Кнопка слайдера влево найдена, выполнение клика.")
        actions = ActionChains(self.driver)
        actions.move_to_element(left_slider).click().perform()
        logger.info("Клик по слайдеру влево выполнен.")

    @allure.step("Перемещение слайдера вправо")
    def right_slider_click(self):
        logger.info("Ожидание появления элемента для слайдера вправо.")
        right_slider = self.wait.until(
            ec.presence_of_element_located(self.RIGHT_SLIDER_BUTTON)
        )
        logger.info("Кнопка слайдера вправо найдена, выполнение клика.")
        actions = ActionChains(self.driver)
        actions.move_to_element(right_slider).click().perform()
        logger.info("Клик по слайдеру вправо выполнен.")

    @allure.step("Просмотр информации о пицце")
    def pizza_info(self):
        logger.info("Ожидание появления элемента пиццы.")
        self.wait.until(ec.visibility_of_element_located(self.PIZZA_INFO)).click()
        logger.info("Пицца найдена, выполнение клика.")

    def broad_pack_search(self, broad_name: str):
        with allure.step(f"Поиск бортика {broad_name}"):
            logger.info("Ожидание появления элемента с выбором бортика.")

            board_pack_element = self.wait.until(
                ec.visibility_of_element_located(self.BROAD_SELECT)
            )

            select = Select(board_pack_element)
            logger.info("Поиск бортика с названием: %s", broad_name)

            for option in select.options:
                if broad_name in option.text:
                    logger.info("Бортик '%s' найден, выполнение клика.", option.text)
                    select.select_by_visible_text(option.text)
                    logger.info("Бортик '%s' выбран.", broad_name)
                    break
            else:
                logger.warning("Бортик с названием '%s' не найден.", broad_name)

    @allure.step("Добавление товара в корзину")
    def add_to_cart_with_boarder(self):
        logger.info("Ожидание появления кнопки добавления товара в корзину.")
        self.wait.until(ec.presence_of_element_located(self.ADD_TO_CART_BUTTON)).click()
        logger.info("Товар добавлен в корзину.")

    @allure.step("Проверка видимости кнопки 'В корзину' на карточке")
    def is_add_to_cart_button_visible_on_card(self, pizza_card):
        try:
            add_button = pizza_card.find_element(*self.ADD_TO_CART_BTN)
            return add_button if add_button.is_displayed() else None
        except:
            return None

    @allure.step("Проверка общей видимости кнопки 'В корзину'")
    def is_add_to_cart_button_visible(self):
        try:
            button = self.wait.until(
                ec.visibility_of_element_located(self.ADD_TO_CART_BTN)
            )
            return button
        except:
            return None

    @allure.step("Наведение курсора на карточку первой пиццы")
    def hover_first_pizza_card(self):
        pizza_card = self.wait.until(
            ec.visibility_of_element_located(self.PIZZA_IMAGE)
        )
        actions = ActionChains(self.driver)
        actions.move_to_element(pizza_card).pause(1).perform()
        logger.info("Курсор наведен на карточку пиццы")
        return pizza_card.find_element(By.XPATH, "//li[contains(@class,'slick-slide slick-active')]//a[contains(@title,'Пицца «4 в 1»')]")

    @allure.step("Клик по изображению пиццы для перехода к деталям")
    def click_pizza_image(self):
        pizza_image = self.wait.until(
            ec.presence_of_element_located(self.PIZZA_IMAGE)
        )
        self.wait.until(
            lambda d: pizza_image.size['width'] > 0 and pizza_image.size['height'] > 0
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", pizza_image)
        time.sleep(0.5)
        pizza_image.click()
        logger.info("Клик по изображению пиццы выполнен")

    @allure.step("Проверка видимости деталей пиццы")
    def is_pizza_details_visible(self):
        try:
            details_locator = ("xpath", '//*[@id="tab-title-description"]/a')
            details = WebDriverWait(self.driver, 5).until(
                ec.visibility_of_element_located(details_locator)
            )
            return details.is_displayed()
        except:
            return False

    @allure.step("Клик по деталям пиццы")
    def click_pizza_details(self):
        details_button = ("xpath", "//a[contains(text(), 'Подробнее') or contains(text(), 'Подробности')]")
        try:
            self.wait.until(ec.element_to_be_clickable(details_button)).click()
            logger.info("Клик по деталям пиццы выполнен")
        except:
            logger.info("Детали пиццы уже открыты")

    @allure.step("Получение текущей суммы корзины из шапки")
    def get_cart_total(self):
        try:
            total_element = self.wait.until(
            ec.presence_of_element_located(("xpath", "//span[@class='amount']"))
            )
            total_text = total_element.text
            return float(total_text.replace('₽', '').replace(',', '.').strip())
        except:
            return 0.0

    @allure.step("Получение количества товаров в корзине")
    def get_cart_count(self):
        try:
            count_element = self.wait.until(
            ec.presence_of_element_located(("xpath", "//span[@class='cart-contents-count']"))
            )
            return int(count_element.text) if count_element.text else 0
        except:
            return 0

    def get_first_pizza_name(self):
        pass
