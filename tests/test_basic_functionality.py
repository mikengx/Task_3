import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.orders_feed_page import OrdersFeedPage


@allure.feature("Проверка основного функционала")
class TestBasicFunctianality:

    @allure.title('переход по клику на «Конструктор»')
    def test_click_button_constructor_opens_main_page(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        login_page.open()
        login_page.header.click_button_constructor()
        assert main_page.check_url_is_main_page()

    @allure.title('переход по клику на «Лента заказов»')
    def test_click_button_orders_feed_opens_orders_feed_page(self, driver):
        main_page = MainPage(driver)
        orders_feed_page = OrdersFeedPage(driver)
        main_page.open()
        main_page.header.click_button_orders_feed()
        assert orders_feed_page.check_url_is_orders_feed_page()

    @allure.title('если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_click_ingredient_opens_modal_window(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_first_ingredient()
        assert main_page.check_modal_window_ingredient_is_displayed()

    @allure.title('всплывающее окно закрывается кликом по крестику')
    def test_click_cross_in_modal_window_closes_modal_window(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_first_ingredient()
        main_page.click_cross_in_modal_window_ingredient()
        assert main_page.check_modal_window_ingredient_is_not_displayed()

    @allure.title('при добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента')
    def test_add_ingredient_in_order_increases_counter(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.drag_and_drop_first_sauce_in_order()
        assert main_page.check_counter_is_one()

    @allure.title('залогиненный пользователь может оформить заказ')
    def test_click_button_create_order_auth_user_creates_order_successfully(self, driver, login_new_user):
        main_page = MainPage(driver)
        main_page.open()
        main_page.drag_and_drop_first_bun_in_order()
        main_page.click_button_create_order()
        assert main_page.check_modal_window_order_is_created_is_displayed()
