from selenium.webdriver.common.by import By


class OrdersFeedPageLocators:
    FIRST_ORDER = (
        By.XPATH, "//*[@class='OrderHistory_listItem__2x95r mb-6'][1]")
    MODAL_WINDOW_INFO_ORDER = (
        By.XPATH, "//*[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']")
    ID_ORDER = (By.XPATH, "//*[@class='text text_type_digits-default']")
    COUNTER_COMPLETED_ALL_TIME = (
        By.XPATH, "(//*[@class='OrderFeed_number__2MbrQ text text_type_digits-large'])[1]")
    COUNTER_COMPLETED_TODAY = (
        By.XPATH, "(//*[@class='OrderFeed_number__2MbrQ text text_type_digits-large'])[2]")
