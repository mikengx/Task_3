from selenium.common.exceptions import NoSuchElementException
import allure
from urls import MAIN_PAGE_URL
from pages.base_page import BasePage
from pages.components import HeaderComponent
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.header = HeaderComponent(driver)

    @allure.step(f'Открыть страницу {MAIN_PAGE_URL}')
    def open(self):
        super().open(MAIN_PAGE_URL)

    @allure.step(f'Проверить, что url страницы: {MAIN_PAGE_URL}')
    def check_url_is_main_page(self):
        return self.check_url_is(MAIN_PAGE_URL)

    @allure.step('Клик на первый ингредиент')
    def click_first_ingredient(self):
        self.click(MainPageLocators.FIRST_BUN)

    @allure.step('Проверить, что модальное окно ингредиента отображается')
    def check_modal_window_ingredient_is_displayed(self):
        return self.find_element(MainPageLocators.MODAL_WINDOW_INGREDIENT).is_displayed()

    @allure.step('Клик на крестик в модальном окне ингредиента')
    def click_cross_in_modal_window_ingredient(self):
        self.click(MainPageLocators.CROSS_IN_MODAL_WINDOW_INGREDIENT)

    @allure.step('Проверить, что модальное окно ингредиента не отображается')
    def check_modal_window_ingredient_is_not_displayed(self):
        try:
            element = self.find_element(
                MainPageLocators.MODAL_WINDOW_INGREDIENT)
            self.wait_invisibility(MainPageLocators.MODAL_WINDOW_INGREDIENT)
            return not element.is_displayed()
        except NoSuchElementException:
            return True

    @allure.step('Перетащить первый соус в заказ')
    def drag_and_drop_first_sauce_in_order(self):
        self.drag_and_drop(MainPageLocators.FIRST_SAUCE,
                           MainPageLocators.ORDER_INGREDIENTS_LIST)

    @allure.step('Перетащить первую булку в заказ')
    def drag_and_drop_first_bun_in_order(self):
        self.drag_and_drop(MainPageLocators.FIRST_BUN,
                           MainPageLocators.ORDER_INGREDIENTS_LIST)

    @allure.step('Проверить, что значение в счетчике: "1"')
    def check_counter_is_one(self):
        return self.text(MainPageLocators.COUNTER_FIRST_SAUCE) == '1'

    @allure.step('Клик на кнопку "Оформить заказ"')
    def click_button_create_order(self):
        self.click(MainPageLocators.BUTTON_CREATE_ORDER)

    @allure.step('Проверить, что модальное окно "Заказ создан" отображается')
    def check_modal_window_order_is_created_is_displayed(self):
        return self.find_element(MainPageLocators.MODAL_WINDOW_ORDER_IS_CREATED).is_displayed()

    @allure.step('Получить id заказа из окна "Заказ создан"')
    def get_id_order(self):
        self.wait_text_locator_is_not_equal_text(
            MainPageLocators.ID_ORDER, '9999')
        return self.text(MainPageLocators.ID_ORDER)
