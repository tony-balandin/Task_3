import allure
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, WebDriverException

from .base_page import BasePage
from ..locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def _wait_ingredient_cards(self, min_count: int = 1) -> None:
        """Wait until at least min_count ingredient cards are present."""
        self.wait_visible(MainPageLocators.MAIN_TITLE)
        self.wait.until(lambda _d: len(self.find_elements(MainPageLocators.INGREDIENT_CARD)) >= min_count)

    @allure.step("Open main page")
    def open_main(self) -> None:
        self.open("")
        self.dismiss_any_modal()

    @allure.step("Click ingredient card by index: {index}")
    def click_ingredient_by_index(self, index: int = 0) -> None:
        self.dismiss_any_modal()
        self._wait_ingredient_cards(index + 1)
        card = self.find_elements(MainPageLocators.INGREDIENT_CARD)[index]
        self.safe_click(card)

    @allure.step("Close modal")
    def close_modal(self) -> None:
        self.dismiss_any_modal()

    def is_ingredient_details_modal_visible(self) -> bool:
        try:
            self.wait_visible(MainPageLocators.INGREDIENT_DETAILS_MODAL)
            return True
        except TimeoutException:
            return False

    @allure.step("Add ingredient to constructor via drag and drop by index: {index}")
    def drag_ingredient_to_constructor(self, index: int = 0) -> None:
        """Drag ingredient card into the constructor.

        Stellar Burgers uses React DnD. The most stable approach is a real mouse drag
        via ActionChains (with JS HTML5 fallback).
        """
        self.dismiss_any_modal()
        self._wait_ingredient_cards(index + 1)

        card = self.find_elements(MainPageLocators.INGREDIENT_CARD)[index]
        before_counter = self.get_ingredient_counter(index)

        target = self.wait_visible(MainPageLocators.CONSTRUCTOR_DROP_ZONE_MIDDLE)

        self.scroll_into_view(card, block="center")
        self.scroll_into_view(target, block="center")

        try:
            (
                self.actions()
                .click_and_hold(card)
                .pause(0.1)
                .move_to_element(target)
                .pause(0.1)
                .release()
                .perform()
            )
        except WebDriverException:
            # fallback below
            pass

        # Wait for counter increment; if not, use HTML5 DnD fallback.
        try:
            self.wait_for(3).until(lambda _d: self.get_ingredient_counter(index) > before_counter)
        except TimeoutException:
            self._html5_drag_and_drop(card, target)

        self.wait_visible(MainPageLocators.CONSTRUCTOR_ITEM)

    def _html5_drag_and_drop(self, source, target) -> None:
        """Fallback HTML5 DnD via JS (helps on Firefox)."""
        script = """
        const source = arguments[0];
        const target = arguments[1];
        const dataTransfer = new DataTransfer();
        function fire(type, elem) {
          const event = new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer });
          elem.dispatchEvent(event);
        }
        fire('dragstart', source);
        fire('dragenter', target);
        fire('dragover', target);
        fire('drop', target);
        fire('dragend', source);
        """
        self.execute_script(script, source, target)

    @allure.step("Get ingredient counter value by index: {index}")
    def get_ingredient_counter(self, index: int = 0) -> int:
        self._wait_ingredient_cards(index + 1)
        card = self.find_elements(MainPageLocators.INGREDIENT_CARD)[index]
        counters = card.find_elements(*MainPageLocators.INGREDIENT_COUNTER)
        if not counters:
            return 0
        value = counters[0].text.strip()
        return int(value) if value.isdigit() else 0

    def get_first_non_bun_index(self) -> int:
        """Return 0-based index of the first ingredient from the \"Соусы\" section."""
        self._wait_ingredient_cards(1)
        cards = self.find_elements(MainPageLocators.INGREDIENT_CARD)

        sauce_locator = (
            By.XPATH,
            "//h2[normalize-space()='Соусы']/following-sibling::ul[1]"
            "//a[contains(@class,'BurgerIngredient_ingredient')][1]",
        )
        sauce_card = self.find_element(sauce_locator)

        for i, card in enumerate(cards):
            if card == sauce_card:
                return i

        raise AssertionError("Sauce ingredient card not found in ingredient list")

    @allure.step("Click 'Войти в аккаунт' button")
    def click_login_button(self) -> None:
        self.click(MainPageLocators.LOGIN_BUTTON)

    @allure.step("Click 'Оформить заказ'")
    def click_order_button(self) -> None:
        self.click(MainPageLocators.ORDER_BUTTON)

    @allure.step("Wait order number in modal")
    def wait_order_number(self) -> str:
        """Wait until the modal shows a non-placeholder order number."""
        self.wait_visible(MainPageLocators.ORDER_NUMBER)

        def has_real_number(_drv):
            try:
                raw = self.find_element(MainPageLocators.ORDER_NUMBER).text
            except StaleElementReferenceException:
                return False

            digits = "".join(ch for ch in (raw or "") if ch.isdigit())
            if not digits or digits == "9999" or len(digits) < 5:
                return False
            return digits

        return str(self.wait.until(has_real_number))
