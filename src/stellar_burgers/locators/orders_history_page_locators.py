from selenium.webdriver.common.by import By

class OrdersHistoryLocators:
    # Order number in history cards. Usually displayed as "#12345" with digits typography.
    ORDER_NUMBERS = (By.XPATH, "//p[contains(@class,'text') and contains(@class,'digits')]")
