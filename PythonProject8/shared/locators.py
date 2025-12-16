#Единые локаторы для обоих фреймворков

class MainLocators:
    CART_ICON = ".cart-contents"
    ADD_TO_CART_BTN = ".add_to_cart_button"
    PIZZA_CARD = "[data-product_id='{id}']"
    PIZZA_CARD2 = "[data-product_id='{id}']"

class CheckoutLocators:
    COUPON_LINK = ".showcoupon"
    COUPON_INPUT = "#coupon_code"
    APPLY_COUPON_BTN = "button[name='apply_coupon']"
    ORDER_TOTAL = ".order-total .amount"
    COUPON_ERROR = ".woocommerce-error"
    DISCOUNT_ELEMENT = ".cart-discount"

    #PIZZA_CARD = (By.CSS_SELECTOR, "[data-product_id='421']")
