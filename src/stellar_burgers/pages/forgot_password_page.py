import allure
from .base_page import BasePage
from ..locators.forgot_password_page_locators import ForgotPasswordLocators


class ForgotPasswordPage(BasePage):
    @allure.step("Enter email and click 'Восстановить'")
    def request_recovery(self, email: str):
        self.wait_visible(ForgotPasswordLocators.EMAIL_INPUT).send_keys(email)
        self.click(ForgotPasswordLocators.RECOVER_BUTTON)
