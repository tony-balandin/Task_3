import allure
from .base_page import BasePage
from ..locators.reset_password_page import ResetPasswordLocators


class ResetPasswordPage(BasePage):
    @allure.step("Toggle password visibility")
    def toggle_visibility(self):

        self.wait_clickable(ResetPasswordLocators.TOGGLE_PASSWORD_VISIBILITY).click()
        self.click(ResetPasswordLocators.PASSWORD_INPUT)

    def is_password_input_active(self) -> bool:
        """Password field becomes 'active' after clicking the eye icon.

        Checking active_element equality is flaky across browsers. The UI marks
        the field as active by adding `input_status_active` to the nearest input
        wrapper.
        """
        from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException

        try:
            inp = self.wait_visible(ResetPasswordLocators.PASSWORD_INPUT)


            try:
                active = self.driver.switch_to.active_element
                if active and active.id == inp.id:
                    return True
            except Exception:
                pass


            wrapper = inp.find_element(
                "xpath", "./ancestor::div[contains(@class,'input')][1]"
            )
            cls = wrapper.get_attribute("class") or ""
            return "input_status_active" in cls
        except (NoSuchElementException, StaleElementReferenceException):
            return False
