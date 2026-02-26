import allure

from .base_page import BasePage
from ..locators.orders_history_page_locators import OrdersHistoryLocators


class OrdersHistoryPage(BasePage):
    @staticmethod
    def _digits(value: str) -> str:
        digits = "".join(ch for ch in (value or "") if ch.isdigit())
        return digits.lstrip("0") or digits

    @allure.step("Get latest order number from history")
    def get_latest_order_number(self) -> str:
        def first_number_present(_drv):
            items = self.find_elements(OrdersHistoryLocators.ORDER_NUMBERS)
            if not items:
                return False
            txt = (items[0].text or "").strip()
            return txt if txt else False

        raw = self.wait.until(first_number_present)
        return self._digits(str(raw))
