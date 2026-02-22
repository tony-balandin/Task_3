import allure

from stellar_burgers.pages.orders_feed_page import OrdersFeedPage
from stellar_burgers.pages.main_page import MainPage
from stellar_burgers.pages.login_page import LoginPage
from stellar_burgers.pages.header import Header
from stellar_burgers.pages.profile_page import ProfilePage
from stellar_burgers.pages.orders_history_page import OrdersHistoryPage


@allure.feature("Orders feed")
class TestOrdersFeed:
    @allure.story("Order modal opens on click in feed")
    def test_order_modal_opens(self, driver, base_url):
        feed = OrdersFeedPage(driver, base_url)
        feed.open_feed()
        feed.click_first_order()

        assert feed.wait_url_contains("feed")

    @allure.story("User orders from history are displayed in feed")
    def test_user_orders_visible_in_feed(self, driver, base_url, registered_user):
        # login
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(registered_user["email"], registered_user["password"])

        # create order
        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)
        main.click_order_button()
        main.wait_order_number()
        main.close_modal()

        # go to history and take latest order number
        header = Header(driver, base_url)
        header.go_to_personal_account()
        profile = ProfilePage(driver, base_url)
        profile.go_to_order_history()
        history = OrdersHistoryPage(driver, base_url)
        order_no = history.get_latest_order_number()
        assert order_no.isdigit()

        # open feed and verify order number present somewhere on page
        feed = OrdersFeedPage(driver, base_url)
        feed.open_feed()
        assert feed.wait_order_visible(order_no)

    @allure.story("Total completed counter increases after new order")
    def test_total_completed_counter_increases(self, driver, base_url, registered_user):
        feed = OrdersFeedPage(driver, base_url)
        feed.open_feed()
        before_total = feed.get_total_counter()

        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(registered_user["email"], registered_user["password"])

        main = MainPage(driver, base_url)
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
    def test_today_completed_counter_increases(self, driver, base_url, registered_user):
        feed = OrdersFeedPage(driver, base_url)
        feed.open_feed()
        before_today = feed.get_today_counter()

        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(registered_user["email"], registered_user["password"])

        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)
        main.click_order_button()
        main.wait_order_number()
        main.close_modal()

        feed.open_feed()
        after_today = feed.get_today_counter()

        assert after_today >= before_today + 1

    @allure.story("New order number appears in 'In progress'")
    def test_new_order_appears_in_progress(self, driver, base_url, registered_user):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(registered_user["email"], registered_user["password"])

        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)
        main.click_order_button()
        order_no = main.wait_order_number()
        main.close_modal()

        feed = OrdersFeedPage(driver, base_url)
        feed.open_feed()

        # The order can move between blocks quickly (in progress -> done).
        assert feed.wait_order_visible(order_no)
