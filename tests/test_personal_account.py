import allure

from stellar_burgers.helpers import random_email, random_password, random_name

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
    def test_go_to_order_history(self, driver, api, user_cleanup):

        user_data = {
            "email": random_email(),
            "password": random_password(),
            "name": random_name(),
        }
        with allure.step("Create user via API"):
            resp = api.post("/auth/register", json=user_data)
        if resp.status_code != 200:
            raise AssertionError(f"User not created: {resp.status_code} {resp.json}")
        access_token = resp.json.get("accessToken") or resp.json.get("access_token")
        user_cleanup(access_token)
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(user_data["email"], user_data["password"])

        header = Header(driver, BASE_URL)
        header.go_to_personal_account()

        profile = ProfilePage(driver, BASE_URL)
        profile.go_to_order_history()

        assert header.wait_url_contains("order-history")

    @allure.story("Logout from account")
    def test_logout(self, driver, api, user_cleanup):

        user_data = {
            "email": random_email(),
            "password": random_password(),
            "name": random_name(),
        }
        with allure.step("Create user via API"):
            resp = api.post("/auth/register", json=user_data)
        if resp.status_code != 200:
            raise AssertionError(f"User not created: {resp.status_code} {resp.json}")
        access_token = resp.json.get("accessToken") or resp.json.get("access_token")
        user_cleanup(access_token)
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(user_data["email"], user_data["password"])

        header = Header(driver, BASE_URL)
        header.go_to_personal_account()

        profile = ProfilePage(driver, BASE_URL)
        profile.logout()

        assert header.wait_url_contains("login")
