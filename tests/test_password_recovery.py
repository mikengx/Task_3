import allure
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title('переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    def test_click_button_password_recovery_opens_recovery_password_page(self, driver):
        login_page = LoginPage(driver)
        forgot_password_page = ForgotPasswordPage(driver)
        login_page.open()
        login_page.click_button_recover_password()
        assert forgot_password_page.check_url_is_forgot_password_page()

    @allure.title('ввод почты и клик по кнопке «Восстановить»')
    def test_set_email_input_click_recovery_button_opens_reset_password_page(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.set_email_input('test@example.com')
        forgot_password_page.click_button_recover()
        assert forgot_password_page.check_url_is_reset_password_page()

    @allure.title('клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его')
    def test_click_button_show_password_makes_password_field_active(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.set_email_input('test@example.com')
        forgot_password_page.click_button_recover()
        forgot_password_page.wait_overlay_invisibility()
        forgot_password_page.click_button_show_password()
        assert forgot_password_page.check_field_password_is_active()
