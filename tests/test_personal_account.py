import allure

from tests.constants import BASE_URL
from stellar_burgers.pages.header import Header
from stellar_burgers.pages.login_page import LoginPage
from stellar_burgers.pages.profile_page import ProfilePage


@allure.feature("Personal account")
class TestPersonalAccount:
    @allure.story("Navigate to personal account")
    def test_go_to_personal_account(self, driver):
        header = Header(driver, BASE_URL)
        header.open("")
        header.go_to_personal_account()

        assert header.wait_url_contains("login")

    @allure.story("Go to order history")
    def test_go_to_order_history(self, driver, registered_user):
        user_data = registered_user
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(user_data["email"], user_data["password"])

        header = Header(driver, BASE_URL)
        header.go_to_personal_account()

        profile = ProfilePage(driver, BASE_URL)
        profile.go_to_order_history()

        assert header.wait_url_contains("order-history")

    @allure.story("Logout from account")
    def test_logout(self, driver, registered_user):
        user_data = registered_user
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(user_data["email"], user_data["password"])

        header = Header(driver, BASE_URL)
        header.go_to_personal_account()

        profile = ProfilePage(driver, BASE_URL)
        profile.logout()

        assert header.wait_url_contains("login")
