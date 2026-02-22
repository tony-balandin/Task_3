import allure

from stellar_burgers.pages.header import Header
from stellar_burgers.pages.login_page import LoginPage
from stellar_burgers.pages.profile_page import ProfilePage


@allure.feature("Personal account")
class TestPersonalAccount:
    @allure.story("Navigate to personal account")
    def test_go_to_personal_account(self, driver, base_url):
        header = Header(driver, base_url)
        header.open("")
        header.go_to_personal_account()

        assert header.wait_url_contains("login")

    @allure.story("Go to order history")
    def test_go_to_order_history(self, driver, base_url, registered_user):
        # login
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(registered_user["email"], registered_user["password"])

        header = Header(driver, base_url)
        header.go_to_personal_account()
        assert header.wait_url_contains("account")

        profile = ProfilePage(driver, base_url)
        profile.go_to_order_history()

        assert header.wait_url_contains("order-history")

    @allure.story("Logout from account")
    def test_logout(self, driver, base_url, registered_user):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(registered_user["email"], registered_user["password"])

        header = Header(driver, base_url)
        header.go_to_personal_account()
        assert header.wait_url_contains("account")

        profile = ProfilePage(driver, base_url)
        profile.logout()

        assert header.wait_url_contains("login")
