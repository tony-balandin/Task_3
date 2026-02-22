import allure

from stellar_burgers.pages.login_page import LoginPage
from stellar_burgers.pages.forgot_password_page import ForgotPasswordPage
from stellar_burgers.pages.reset_password_page import ResetPasswordPage


@allure.feature("Password recovery")
class TestPasswordRecovery:
    @allure.story("Navigate to forgot password")
    def test_go_to_password_recovery_by_button(self, driver, base_url):
        page = LoginPage(driver, base_url)
        page.open_login()
        page.go_to_forgot_password()

        assert page.wait_url_contains("forgot-password")

    @allure.story("Submit email for recovery")
    def test_enter_email_and_click_recover(self, driver, base_url, user_data):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.go_to_forgot_password()

        forgot = ForgotPasswordPage(driver, base_url)
        forgot.request_recovery(user_data["email"])

        assert forgot.wait_url_contains("reset-password")

    @allure.story("Toggle password makes input active")
    def test_toggle_password_visibility_activates_input(self, driver, base_url, user_data):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.go_to_forgot_password()

        forgot = ForgotPasswordPage(driver, base_url)
        forgot.request_recovery(user_data["email"])

        reset = ResetPasswordPage(driver, base_url)
        reset.toggle_visibility()

        assert reset.is_password_input_active()
