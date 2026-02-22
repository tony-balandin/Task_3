from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.common.exceptions import TimeoutException

from stellar_burgers.locators.common import CommonLocators


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str):
        self.driver = driver
        self.base_url = base_url.rstrip("/") + "/"
        self.wait = WebDriverWait(driver, 20)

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
        Use a single deterministic action: scroll + JS click.
        """
        self.dismiss_any_modal()
        el = self.wait_clickable(locator)
        self.safe_click(el)

    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_url_contains(self, text: str):
        return self.wait.until(EC.url_contains(text))

    def wait_url_not_contains(self, text: str):
        """Wait until current URL does NOT contain the given substring."""
        try:
            return self.wait.until_not(EC.url_contains(text))
        except TimeoutException:
            return False

    def wait_text_in(self, locator, text: str):
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def dismiss_any_modal(self) -> None:
        """Best-effort закрытие любого модального оверлея (если остался на странице).

        В Stellar Burgers модалки на CSS-modules: суффиксы классов меняются.
        Плюс Selenium нередко считает кнопку закрытия не "clickable" из-за анимаций.
        Поэтому закрываем устойчиво:
        - ждём видимый overlay коротко
        - кликаем по кнопке закрытия через JS
        - если не получилось — кликаем по overlay
        """

        short_wait = WebDriverWait(self.driver, 1)

        try:
            overlay = short_wait.until(EC.visibility_of_element_located(CommonLocators.MODAL_OVERLAY))
        except TimeoutException:
            return

        # 1) Пробуем закрыть по крестику (JS-клик стабильнее)
        try:
            close_btn = self.driver.find_element(*CommonLocators.MODAL_CLOSE_BUTTON)
            self.driver.execute_script("arguments[0].click();", close_btn)
        except Exception:
            # 2) Фолбэк: клик по overlay
            try:
                self.driver.execute_script("arguments[0].click();", overlay)
            except Exception:
                return

        # Дождаться исчезновения оверлея
        try:
            WebDriverWait(self.driver, 5).until(
                EC.invisibility_of_element_located(CommonLocators.MODAL_OVERLAY)
            )
        except TimeoutException:
            # best-effort: не падаем на уборке модалки
            return

    def safe_click(self, element) -> None:
        """Клик с защитой от overlay/intercept и прокруткой в видимую область."""
        try:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center', inline: 'center'});", element
            )
        except Exception:
            pass

        # 1) пробуем нативный клик
        try:
            element.click()
            return
        except ElementClickInterceptedException:
            # есть оверлей
            pass
        except Exception:
            pass

        # 2) JS click
        try:
            self.driver.execute_script("arguments[0].click();", element)
        except Exception:
            # 3) ещё раз после попытки закрыть модалку
            self.dismiss_any_modal()
            element.click()
