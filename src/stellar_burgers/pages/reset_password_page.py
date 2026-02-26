import allure
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException

from .base_page import BasePage
from ..locators.reset_password_page_locators import ResetPasswordLocators


class ResetPasswordPage(BasePage):
    @allure.step("Toggle password visibility")
    def toggle_visibility(self) -> None:
        self.wait_clickable(ResetPasswordLocators.TOGGLE_PASSWORD_VISIBILITY).click()
        self.click(ResetPasswordLocators.PASSWORD_INPUT)

    def is_password_input_active(self) -> bool:
        """Password field becomes 'active' after clicking the eye icon."""
        try:
            inp = self.wait_visible(ResetPasswordLocators.PASSWORD_INPUT)

            try:
                active = self.active_element()
                if active and active.id == inp.id:
                    return True
            except WebDriverException:
                pass

            wrapper = inp.find_element("xpath", "./ancestor::div[contains(@class,'input')][1]")
            cls = wrapper.get_attribute("class") or ""
            return "input_status_active" in cls
        except (NoSuchElementException, StaleElementReferenceException):
            return False
