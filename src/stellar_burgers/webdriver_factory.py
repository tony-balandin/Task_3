import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


class WebDriverFactory:
    """Simple factory for creating WebDriver instances for supported browsers."""

    @staticmethod
    def create(browser_name: str):
        headless = os.getenv("HEADLESS") == "1"

        if browser_name == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless=new")
            options.add_argument("--window-size=1400,900")
            return webdriver.Chrome(options=options)

        if browser_name == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("-headless")
            drv = webdriver.Firefox(options=options)
            drv.set_window_size(1400, 900)
            return drv

        raise ValueError(f"Unsupported browser: {browser_name}")
