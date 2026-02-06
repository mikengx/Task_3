import allure
from urls import FORGOT_PASSWORD_PAGE_URL, RESET_PASSWORD_PAGE_URL
from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators


class ForgotPasswordPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step(f'Открыть страницу {FORGOT_PASSWORD_PAGE_URL}')
    def open(self):
        super().open(FORGOT_PASSWORD_PAGE_URL)

    @allure.step(f'Проверить, что url страницы: {FORGOT_PASSWORD_PAGE_URL}')
    def check_url_is_forgot_password_page(self):
        return self.check_url_is(FORGOT_PASSWORD_PAGE_URL)

    @allure.step('Заполнить поле email: {text}')
    def set_email_input(self, text):
        self.send_keys(ForgotPasswordPageLocators.INPUT_EMAIL, text)

    @allure.step('Клик на кнопку "Восстановить"')
    def click_button_recover(self):
        self.click(ForgotPasswordPageLocators.BUTTON_RECOVER)

    @allure.step(f'Проверить, что url страницы: {RESET_PASSWORD_PAGE_URL}')
    def check_url_is_reset_password_page(self):
        return self.check_url_is(RESET_PASSWORD_PAGE_URL)

    @allure.step('Клик на кнопку "Показать пароль" (иконка глаза)')
    def click_button_show_password(self):
        self.click(ForgotPasswordPageLocators.BUTTON_SHOW_PASSWORD)

    @allure.step('Проверить, что поле "Пароль" активно')
    def check_field_password_is_active(self):
        return self.find_element(ForgotPasswordPageLocators.FIELD_PASSWORD_IS_ACTIVE).is_displayed()
