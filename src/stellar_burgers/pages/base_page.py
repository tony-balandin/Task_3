from __future__ import annotations

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    JavascriptException,
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from stellar_burgers.locators.common_page_locators import CommonLocators


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str):
        self.driver = driver
        self.base_url = base_url.rstrip("/") + "/"
        self.wait = WebDriverWait(driver, 20)

    # --- low-level driver wrappers (to keep page objects free of direct driver calls) ---
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def execute_script(self, script: str, *args):
        return self.driver.execute_script(script, *args)

    def refresh(self) -> None:
        self.driver.refresh()

    def actions(self) -> ActionChains:
        return ActionChains(self.driver)

    def active_element(self):
        return self.driver.switch_to.active_element

    def wait_for(self, timeout: int, poll_frequency: float | None = None) -> WebDriverWait:
        kwargs = {}
        if poll_frequency is not None:
            kwargs["poll_frequency"] = poll_frequency
        return WebDriverWait(self.driver, timeout, **kwargs)

    def scroll_into_view(self, element, block: str = "center", inline: str = "center") -> None:
        self.execute_script(
            f"arguments[0].scrollIntoView({{block: '{block}', inline: '{inline}'}});",
            element,
        )

    def js_click(self, element) -> None:
        self.execute_script("arguments[0].click();", element)

    # --- common waits / actions ---
    def open(self, path: str = "") -> None:
        url = self.base_url + path.lstrip("/")
        self.driver.get(url)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator) -> None:
        """Click element reliably.

        For this React app, native WebDriver clicks are frequently intercepted/ignored.
        Use a deterministic action: scroll + safe click (native -> JS fallback).
        """
        self.dismiss_any_modal()
        el = self.wait_clickable(locator)
        self.safe_click(el)

    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_url_contains(self, text: str):
        return self.wait.until(EC.url_contains(text))

    def wait_url_not_contains(self, text: str) -> bool:
        """Wait until current URL does NOT contain the given substring."""
        try:
            return bool(self.wait.until_not(EC.url_contains(text)))
        except TimeoutException:
            return False

    def wait_text_in(self, locator, text: str):
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def dismiss_any_modal(self) -> None:
        """Best-effort closing for any modal overlay if it is present."""
        short_wait = WebDriverWait(self.driver, 1)

        try:
            overlay = short_wait.until(EC.visibility_of_element_located(CommonLocators.MODAL_OVERLAY))
        except TimeoutException:
            return

        # 1) Try close button (JS click is usually more stable on animated UI)
        try:
            close_btn = self.find_element(CommonLocators.MODAL_CLOSE_BUTTON)
            self.js_click(close_btn)
        except (NoSuchElementException, StaleElementReferenceException, JavascriptException, WebDriverException):
            # 2) Fallback: click the overlay itself
            try:
                self.js_click(overlay)
            except (StaleElementReferenceException, JavascriptException, WebDriverException):
                return

        # Wait for overlay to disappear (best-effort)
        try:
            WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(CommonLocators.MODAL_OVERLAY))
        except TimeoutException:
            return

    def safe_click(self, element) -> None:
        """Click with scroll + JS fallback, without catching broad exceptions."""
        try:
            self.scroll_into_view(element)
        except (StaleElementReferenceException, JavascriptException, WebDriverException):
            # if the element is stale, the following click will surface the real failure
            pass

        # 1) Native click first
        try:
            element.click()
            return
        except ElementClickInterceptedException:
            # overlay might be present
            pass
        except WebDriverException:
            pass

        # 2) JS click
        try:
            self.js_click(element)
        except (StaleElementReferenceException, JavascriptException, WebDriverException):
            # 3) One more attempt after best-effort modal dismissal
            self.dismiss_any_modal()
            element.click()
