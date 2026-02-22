import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage
from ..locators.common import CommonLocators
from ..locators.main_page import MainPageLocators


class MainPage(BasePage):
    def _wait_ingredient_cards(self, min_count: int = 1):
        """Wait until at least min_count ingredient cards are present."""
        self.wait_visible(MainPageLocators.MAIN_TITLE)
        self.wait.until(lambda d: len(d.find_elements(*MainPageLocators.INGREDIENT_CARD)) >= min_count)

    @allure.step("Open main page")
    def open_main(self):
        self.open("")

        self.dismiss_any_modal()

    @allure.step("Click ingredient card by index: {index}")
    def click_ingredient_by_index(self, index: int = 0):
        self.dismiss_any_modal()
        self._wait_ingredient_cards(index + 1)
        card = self.driver.find_elements(*MainPageLocators.INGREDIENT_CARD)[index]
        self.safe_click(card)

    @allure.step("Close modal")
    def close_modal(self):

        self.dismiss_any_modal()

    def is_ingredient_details_modal_visible(self) -> bool:
        try:
            self.wait_visible(MainPageLocators.INGREDIENT_DETAILS_MODAL)
            return True
        except Exception:
            return False

    @allure.step("Add ingredient to constructor via drag and drop by index: {index}")
    def drag_ingredient_to_constructor(self, index: int = 0):
        """Drag ingredient card into the constructor.

        В Stellar Burgers используется React DnD. На практике самый стабильный способ
        — реальный mouse drag через ActionChains (и небольшой ретрай).
        """
        self.dismiss_any_modal()
        self._wait_ingredient_cards(index + 1)
        card = self.driver.find_elements(*MainPageLocators.INGREDIENT_CARD)[index]

        before_counter = self.get_ingredient_counter(index)

        target = self.wait_visible(MainPageLocators.CONSTRUCTOR_DROP_ZONE_MIDDLE)

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", card)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target)

        actions = ActionChains(self.driver)
        try:
            actions.click_and_hold(card).pause(0.1).move_to_element(target).pause(0.1).release().perform()
        except Exception:
            pass

        try:
            WebDriverWait(self.driver, 3).until(lambda d: self.get_ingredient_counter(index) > before_counter)
        except Exception:
            self._html5_drag_and_drop(card, target)

        self.wait_visible(MainPageLocators.CONSTRUCTOR_ITEM)

    def _html5_drag_and_drop(self, source, target) -> None:
        """Fallback HTML5 DnD через JS (помогает на Firefox)."""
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
        self.driver.execute_script(script, source, target)

    @allure.step("Get ingredient counter value by index: {index}")
    def get_ingredient_counter(self, index: int = 0) -> int:
        self._wait_ingredient_cards(index + 1)
        card = self.driver.find_elements(*MainPageLocators.INGREDIENT_CARD)[index]
        counters = card.find_elements(*MainPageLocators.INGREDIENT_COUNTER)
        if not counters:
            return 0
        value = counters[0].text.strip()
        return int(value) if value.isdigit() else 0

    def get_first_non_bun_index(self) -> int:
        """Return 0-based index of the first ingredient from the "Соусы" section."""
        self._wait_ingredient_cards(1)
        cards = self.driver.find_elements(*MainPageLocators.INGREDIENT_CARD)

        sauce_card = self.driver.find_element(
            By.XPATH,
            "//h2[normalize-space()='Соусы']/following-sibling::ul[1]"
            "//a[contains(@class,'BurgerIngredient_ingredient')][1]",
        )
        for i, card in enumerate(cards):
            if card == sauce_card:
                return i

        raise AssertionError("Sauce ingredient card not found in ingredient list")

    @allure.step("Click 'Войти в аккаунт' button")
    def click_login_button(self):
        self.click(MainPageLocators.LOGIN_BUTTON)

    @allure.step("Click 'Оформить заказ'")
    def click_order_button(self):
        btn = self.wait_clickable(MainPageLocators.ORDER_BUTTON)
        try:
            btn.click()
        except Exception:

            self.driver.execute_script("arguments[0].click();", btn)

    @allure.step("Wait order number in modal")
    def wait_order_number(self) -> str:
        """Wait until the modal shows a non-placeholder order number.

        The UI may temporarily render "9999" and can re-render the number node,
        so read text via fresh lookups and extract only digits.
        """

        from selenium.common.exceptions import StaleElementReferenceException

        self.wait_visible(MainPageLocators.ORDER_NUMBER)

        def has_real_number(drv):
            try:
                raw = drv.find_element(*MainPageLocators.ORDER_NUMBER).text
            except StaleElementReferenceException:
                return False

            digits = "".join(ch for ch in (raw or "") if ch.isdigit())
            if not digits:
                return False

            if digits == "9999":
                return False


            if len(digits) < 5:
                return False

            return digits

        return str(self.wait.until(has_real_number))
