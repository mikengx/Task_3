from selenium.webdriver.common.by import By


class HeaderComponentsLocators:
    BUTTON_PERSONAL_ACCOUNT = (By.XPATH, "//a[@href='/account']")
    BUTTON_CONSTRUCTOR = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    BUTTON_ORDERS_FEED = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")
