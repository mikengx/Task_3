import allure
from pages.personal_account_page import PersonalAccountPage
from pages.main_page import MainPage
from pages.login_page import LoginPage


@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title('переход по клику на «Личный кабинет» авторизованным пользователем')
    def test_click_personal_account_auth_user_opens_account_page(self, driver, login_new_user):
        main_page = MainPage(driver)
        personal_account_page = PersonalAccountPage(driver)
        main_page.header.click_button_personal_account()
        assert personal_account_page.check_url_is_personal_account_page()

    @allure.title('переход на страницу "Авторизация" неавторизованным пользователем')
    def test_click_personal_account_unauth_user_opens_login_page(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        main_page.open()
        main_page.header.click_button_personal_account()
        assert login_page.check_url_is_login_page()

    @allure.title('переход в раздел «История заказов»')
    def test_click_orders_history_opens_orders_list(self, driver, login_new_user):
        main_page = MainPage(driver)
        personal_account_page = PersonalAccountPage(driver)
        main_page.header.click_button_personal_account()
        personal_account_page.wait_overlay_invisibility()
        personal_account_page.click_orders_history()
        assert personal_account_page.check_url_is_orders_history_page()

    @allure.title('выход из аккаунта')
    def test_click_button_logout_open_login_page(self, driver, login_new_user):
        main_page = MainPage(driver)
        personal_account_page = PersonalAccountPage(driver)
        login_page = LoginPage(driver)
        main_page.header.click_button_personal_account()
        personal_account_page.click_button_logout()
        assert login_page.check_url_is_login_page()
