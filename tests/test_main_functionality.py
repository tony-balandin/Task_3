import allure

from stellar_burgers.helpers import random_email, random_password, random_name

from tests.constants import BASE_URL
from stellar_burgers.pages.header import Header
from stellar_burgers.pages.login_page import LoginPage
from stellar_burgers.pages.main_page import MainPage


@allure.feature("Main functionality")
class TestMainFunctionality:
    @allure.story("Navigate by Constructor button")
    def test_go_to_constructor(self, driver):
        header = Header(driver, BASE_URL)
        header.open("feed")
        header.go_to_constructor()

        assert header.wait_url_contains(BASE_URL.rstrip("/"))

    @allure.story("Navigate by Feed button")
    def test_go_to_feed(self, driver):
        header = Header(driver, BASE_URL)
        header.open("")
        header.go_to_feed()

        assert header.wait_url_contains("feed")

    @allure.story("Ingredient details modal opens on click")
    def test_ingredient_details_modal_opens(self, driver):
        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.click_ingredient_by_index(0)

        assert main.is_ingredient_details_modal_visible()

    @allure.story("Ingredient details modal closes by X")
    def test_ingredient_details_modal_closes(self, driver):
        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.click_ingredient_by_index(0)
        main.close_modal()

        assert main.wait_invisible(("xpath", "//h2[text()='Детали ингредиента']"))

    @allure.story("Ingredient counter increases after adding to order")
    def test_ingredient_counter_increases(self, driver):
        main = MainPage(driver, BASE_URL)
        main.open_main()

        # Use a non-bun ingredient: buns often increment counter by 2.
        idx = main.get_first_non_bun_index()
        before = main.get_ingredient_counter(idx)
        main.drag_ingredient_to_constructor(idx)
        after = main.get_ingredient_counter(idx)

        assert after == before + 1

    @allure.story("Authorized user can place an order")
    def test_authorized_user_can_place_order(self, driver, api, user_cleanup):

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

        # Add bun + ingredient (bun twice in constructor; use two drags for stability)
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)

        main.click_order_button()
        order_no = main.wait_order_number()

        assert order_no.isdigit()
