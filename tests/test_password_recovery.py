import allure

from tests.constants import BASE_URL
from stellar_burgers.helpers import random_email
from stellar_burgers.pages.forgot_password_page import ForgotPasswordPage
from stellar_burgers.pages.login_page import LoginPage
from stellar_burgers.pages.reset_password_page import ResetPasswordPage


@allure.feature("Password recovery")
class TestPasswordRecovery:
    @allure.story("Navigate to forgot password")
    def test_go_to_password_recovery_by_button(self, driver):
        page = LoginPage(driver, BASE_URL)
        page.open_login()
        page.go_to_forgot_password()

        assert page.wait_url_contains("forgot-password")

    @allure.story("Submit email for recovery")
    def test_enter_email_and_click_recover(self, driver):
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.go_to_forgot_password()

        forgot = ForgotPasswordPage(driver, BASE_URL)
        forgot.request_recovery(random_email())

        assert forgot.wait_url_contains("reset-password")

    @allure.story("Toggle password makes input active")
    def test_toggle_password_visibility_activates_input(self, driver):
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.go_to_forgot_password()

        forgot = ForgotPasswordPage(driver, BASE_URL)
        forgot.request_recovery(random_email())

        reset = ResetPasswordPage(driver, BASE_URL)
        reset.toggle_visibility()

        assert reset.is_password_input_active()
