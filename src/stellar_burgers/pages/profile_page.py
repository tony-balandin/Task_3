import allure
from .base_page import BasePage
from ..locators.profile_page_locators import ProfilePageLocators


class ProfilePage(BasePage):
    @allure.step("Go to order history section")
    def go_to_order_history(self):
        self.click(ProfilePageLocators.ORDER_HISTORY_NAV)

    @allure.step("Logout")
    def logout(self):
        self.click(ProfilePageLocators.LOGOUT_BUTTON)
