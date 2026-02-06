from selenium.webdriver.common.by import By


class ForgotPasswordPageLocators:
    INPUT_EMAIL = (
        By.XPATH, "//*[@class= 'text input__textfield text_type_main-default']")
    BUTTON_RECOVER = (
        By.XPATH, "//*[@class= 'button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_medium__3zxIa']")
    BUTTON_SHOW_PASSWORD = (
        By.XPATH, "//*[@class='input__icon input__icon-action']")
    FIELD_PASSWORD_IS_ACTIVE = (
        By.XPATH, "//*[@class='input pr-6 pl-6 input_type_text input_size_default input_status_active']")
