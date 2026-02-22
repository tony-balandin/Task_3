import allure

from stellar_burgers.pages.header import Header
from stellar_burgers.pages.main_page import MainPage
from stellar_burgers.pages.login_page import LoginPage


@allure.feature("Main functionality")
class TestMainFunctionality:
    @allure.story("Navigate by Constructor button")
    def test_go_to_constructor(self, driver, base_url):
        header = Header(driver, base_url)
        header.open("feed")
        header.go_to_constructor()

        assert header.wait_url_contains(base_url.rstrip("/"))

    @allure.story("Navigate by Feed button")
    def test_go_to_feed(self, driver, base_url):
        header = Header(driver, base_url)
        header.open("")
        header.go_to_feed()

        assert header.wait_url_contains("feed")

    @allure.story("Ingredient details modal opens on click")
    def test_ingredient_details_modal_opens(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_main()
        main.click_ingredient_by_index(0)

        assert main.is_ingredient_details_modal_visible()

    @allure.story("Ingredient details modal closes by X")
    def test_ingredient_details_modal_closes(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_main()
        main.click_ingredient_by_index(0)
        assert main.is_ingredient_details_modal_visible()

        main.close_modal()
        # modal title should disappear
        assert main.wait_invisible(("xpath", "//h2[text()='Детали ингредиента']"))

    @allure.story("Ingredient counter increases after adding to order")
    def test_ingredient_counter_increases(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_main()

        # Use a non-bun ingredient: buns often increment counter by 2.
        idx = main.get_first_non_bun_index()
        before = main.get_ingredient_counter(idx)
        main.drag_ingredient_to_constructor(idx)
        after = main.get_ingredient_counter(idx)

        assert after == before + 1

    @allure.story("Authorized user can place an order")
    def test_authorized_user_can_place_order(self, driver, base_url, registered_user):
        # login
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(registered_user["email"], registered_user["password"])

        main = MainPage(driver, base_url)
        main.open_main()

        # add bun + ingredient (bun twice in constructor; use two drags for stability)
        main.drag_ingredient_to_constructor(0)
        main.drag_ingredient_to_constructor(1)

        main.click_order_button()
        order_no = main.wait_order_number()

        assert order_no.isdigit()
