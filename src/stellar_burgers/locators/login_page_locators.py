from selenium.webdriver.common.by import By


class LoginPageLocators:
    # In the UI, <label> and <input> are siblings inside the same wrapper div.
    EMAIL_INPUT = (By.XPATH, "//div[contains(@class,'input')][.//label[normalize-space()='Email']]//input")
    PASSWORD_INPUT = (By.XPATH, "//div[contains(@class,'input')][.//label[normalize-space()='Пароль']]//input")

    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")
    # Alias used by some page objects/tests
    LOGIN_SUBMIT = LOGIN_BUTTON


    # Ссылка восстановления пароля на странице логина
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(@href,'/forgot-password')]")
