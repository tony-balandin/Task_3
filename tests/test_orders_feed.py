import allure

from stellar_burgers.helpers import random_email, random_password, random_name

from tests.constants import BASE_URL
from stellar_burgers.pages.header import Header
from stellar_burgers.pages.login_page import LoginPage
from stellar_burgers.pages.main_page import MainPage
from stellar_burgers.pages.orders_feed_page import OrdersFeedPage
from stellar_burgers.pages.orders_history_page import OrdersHistoryPage
from stellar_burgers.pages.profile_page import ProfilePage


@allure.feature("Orders feed")
class TestOrdersFeed:
    @allure.story("Order modal opens on click in feed")
    def test_order_modal_opens(self, driver):
        feed = OrdersFeedPage(driver, BASE_URL)
        feed.open_feed()
        feed.click_first_order()

        assert feed.wait_url_contains("feed")

    @allure.story("User orders from history are displayed in feed")
    def test_user_orders_visible_in_feed(self, driver, api, user_cleanup):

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

        # create order
        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)
        main.click_order_button()
        main.wait_order_number()
        main.close_modal()

        # go to history and take latest order number
        header = Header(driver, BASE_URL)
        header.go_to_personal_account()
        profile = ProfilePage(driver, BASE_URL)
        profile.go_to_order_history()
        history = OrdersHistoryPage(driver, BASE_URL)
        order_no = history.get_latest_order_number()

        # open feed and verify order number present somewhere on page
        feed = OrdersFeedPage(driver, BASE_URL)
        feed.open_feed()

        assert feed.wait_order_visible(order_no)

    @allure.story("Total completed counter increases after new order")
    def test_total_completed_counter_increases(self, driver, api, user_cleanup):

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
        feed = OrdersFeedPage(driver, BASE_URL)
        feed.open_feed()
        before_total = feed.get_total_counter()

        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(user_data["email"], user_data["password"])

        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)
        main.click_order_button()
        main.wait_order_number()
        main.close_modal()

        feed.open_feed()
        after_total = feed.get_total_counter()

        assert after_total >= before_total + 1

    @allure.story("Today completed counter increases after new order")
    def test_today_completed_counter_increases(self, driver, api, user_cleanup):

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
        feed = OrdersFeedPage(driver, BASE_URL)
        feed.open_feed()
        before_today = feed.get_today_counter()

        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(user_data["email"], user_data["password"])

        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)
        main.click_order_button()
        main.wait_order_number()
        main.close_modal()

        feed.open_feed()
        after_today = feed.get_today_counter()

        assert after_today >= before_today + 1

    @allure.story("New order number appears in feed")
    def test_new_order_appears_in_feed(self, driver, api, user_cleanup):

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

        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)
        main.click_order_button()
        order_no = main.wait_order_number()
        main.close_modal()

        feed = OrdersFeedPage(driver, BASE_URL)
        feed.open_feed()

        assert feed.wait_order_visible(order_no)
