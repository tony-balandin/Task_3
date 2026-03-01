from selenium.webdriver.common.by import By

class ResetPasswordLocators:
    # Reset password page uses Russian placeholder/name "Введите новый пароль".
    # The input type can be 'password' or 'text' after clicking the eye icon.
    PASSWORD_INPUT = (
        By.XPATH,
        "//input[( @type='password' or @type='text') and ( @name='Введите новый пароль' or @placeholder='Введите новый пароль' or @aria-label='Введите новый пароль')]",
    )

    # Eye icon
    TOGGLE_PASSWORD_VISIBILITY = (By.CSS_SELECTOR, "div.input__icon.input__icon-action")

    # After clicking the eye icon, focus should move to the password input.
    # The active state is reflected by 'input_status_active' on the wrapper div.
    ACTIVE_INPUT_WRAPPER = (By.CSS_SELECTOR, "div.input.input_status_active")

    # Relative locator: wrapper div for a given input element
    INPUT_WRAPPER_REL = (By.XPATH, "./ancestor::div[contains(@class,'input')][1]")
