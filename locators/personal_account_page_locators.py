from selenium.webdriver.common.by import By


class PersonalAccountPageLocators:
    BUTTON_ORDERS_HISTORY = (By.XPATH, "//a[@href='/account/order-history']")
    BUTTON_LOGOUT = (
        By.XPATH, "//button[@class='Account_button__14Yp3 text text_type_main-medium text_color_inactive']")
    ID_ORDER = (By.XPATH, "//*[@class='text text_type_digits-default']")
