import allure

from .base_page import BasePage
from ..locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    @allure.step("Open login page")
    def open_login(self):
        self.open("login")

    @allure.step("Login with email={email}")
    def login(self, email: str, password: str):
        email_el = self.wait_visible(LoginPageLocators.EMAIL_INPUT)
        email_el.clear()
        email_el.send_keys(email)

        pwd_el = self.wait_visible(LoginPageLocators.PASSWORD_INPUT)
        pwd_el.clear()
        pwd_el.send_keys(password)
        self.click(LoginPageLocators.LOGIN_SUBMIT)
        # After successful login the app redirects away from /login.
        self.wait_url_not_contains("login")

    @allure.step("Go to forgot password page")
    def go_to_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)
