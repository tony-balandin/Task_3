from selenium.webdriver.common.by import By

class ProfilePageLocators:
    PROFILE_NAV = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_NAV = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
