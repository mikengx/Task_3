from selenium.webdriver.common.by import By


class MainPageLocators:
    FIRST_BUN = (
        By.XPATH, "(//*[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'])[1]")
    MODAL_WINDOW_INGREDIENT = (
        By.XPATH, "//*[@class='Modal_modal__contentBox__sCy8X pt-10 pb-15']")
    CROSS_IN_MODAL_WINDOW_INGREDIENT = (
        By.XPATH, "(//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK'])[1]")
    FIRST_SAUCE = (
        By.XPATH, "//*[@class='BurgerIngredients_ingredients__list__2A-mT'][2]/*[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'][1]")
    COUNTER_FIRST_SAUCE = (By.XPATH, "//*[@class='BurgerIngredients_ingredients__list__2A-mT'][2]/"
                           "*[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'][1]//*[@class='counter_counter__num__3nue1']")
    ORDER_INGREDIENTS_LIST = (
        By.XPATH, "//*[@class='constructor-element__price']")
    BUTTON_CREATE_ORDER = (
        By.XPATH, "//*[@class='button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_large__G21Vg']")
    MODAL_WINDOW_ORDER_IS_CREATED = (
        By.XPATH, "//*[@class='Modal_modal__contentBox__sCy8X pt-30 pb-30']")
    ID_ORDER = (
        By.XPATH, "//*[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']")
