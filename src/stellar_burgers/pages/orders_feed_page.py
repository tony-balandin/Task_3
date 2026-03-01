import time

import allure
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, WebDriverException

from .base_page import BasePage
from ..locators.orders_feed_page_locators import OrdersFeedLocators


class OrdersFeedPage(BasePage):
    @staticmethod
    def _digits(value: str) -> str:
        """Extract digits and normalize."""
        digits = "".join(ch for ch in (value or "") if ch.isdigit())
        return digits.lstrip("0") or digits

    @allure.step("Open orders feed page")
    def open_feed(self) -> None:
        self.open("feed")

    @allure.step("Click first order card in feed")
    def click_first_order(self) -> None:
        self.click(OrdersFeedLocators.ORDER_CARD)

    def get_total_counter(self) -> int:
        txt = self.wait_visible(OrdersFeedLocators.COUNTER_TOTAL).text.strip()
        return int(txt) if txt.isdigit() else 0

    def get_today_counter(self) -> int:
        txt = self.wait_visible(OrdersFeedLocators.COUNTER_TODAY).text.strip()
        return int(txt) if txt.isdigit() else 0

    def in_progress_numbers(self) -> list[str]:
        return self._numbers_from(OrdersFeedLocators.IN_PROGRESS_NUMBERS)

    def done_numbers(self) -> list[str]:
        return self._numbers_from(OrdersFeedLocators.DONE_NUMBERS)

    def card_numbers(self) -> list[str]:
        return self._numbers_from(OrdersFeedLocators.ORDER_NUMBERS_IN_CARDS)

    def _numbers_from(self, locator) -> list[str]:
        """Safely collect order numbers.

        The feed re-renders frequently; reading element.text may raise
        StaleElementReferenceException. Treat staleness as "no data" and let
        explicit waits retry.
        """
        try:
            els = self.find_elements(locator)
        except WebDriverException:
            return []

        out: list[str] = []
        for el in els:
            try:
                num = self._digits(el.text)
                if num:
                    out.append(num)
            except StaleElementReferenceException:
                return []
            except WebDriverException:
                continue
        return out

    def all_visible_numbers(self) -> list[str]:
        return self.card_numbers() + self.in_progress_numbers() + self.done_numbers()

    def wait_order_visible(self, order_no: str, timeout: int = 90) -> bool:
        """Wait until the given order number appears on the feed page."""
        target = self._digits(order_no)
        if not target:
            return False

        last_refresh = 0.0

        def condition(_drv):
            nonlocal last_refresh

            try:
                if target in self.all_visible_numbers():
                    return True
            except StaleElementReferenceException:
                return False

            # If the websocket feed stalls, refresh forces re-subscribe.
            now = time.monotonic()
            if now - last_refresh > 10:
                try:
                    self.refresh()
                except WebDriverException:
                    pass
                last_refresh = now

            return False

        try:
            self.wait_for(timeout, poll_frequency=1.0).until(condition)
            return True
        except TimeoutException:
            return False
