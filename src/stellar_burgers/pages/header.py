import allure
from .base_page import BasePage
from ..locators.common_page_locators import CommonLocators


class Header(BasePage):
    @allure.step("Go to personal account")
    def go_to_personal_account(self):
        self.click(CommonLocators.HEADER_PERSONAL_ACCOUNT)

    @allure.step("Go to constructor")
    def go_to_constructor(self):
        self.click(CommonLocators.HEADER_CONSTRUCTOR)

    @allure.step("Go to orders feed")
    def go_to_feed(self):
        self.click(CommonLocators.HEADER_FEED)
