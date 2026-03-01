from selenium.webdriver.common.by import By


class CommonLocators:
    # Хедер: используем href + текст, чтобы не зависеть от hash-суффиксов классов.
    HEADER_CONSTRUCTOR = (
        By.XPATH,
        "//header//a[@href='/' and .//p[normalize-space()='Конструктор']]",
    )
    HEADER_FEED = (
        By.XPATH,
        "//header//a[contains(@href,'/feed') and .//p[normalize-space()='Лента Заказов']]",
    )
    HEADER_PERSONAL_ACCOUNT = (
        By.XPATH,
        "//header//a[contains(@href,'/account') and .//p[normalize-space()='Личный Кабинет']]",
    )

    # Modals
    # В проекте используются CSS-modules, поэтому суффиксы классов меняются.
    # Делаем локаторы устойчивыми: ищем по стабильной части имени.
    MODAL = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal__')] | //div[contains(@class,'Modal_modal__')]",
    )
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class,'Modal_modal_overlay')]")

    # Внутри модалки первая кнопка — крестик закрытия.
    # (Другие кнопки находятся уже в контенте модалки.)
    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        "(//section[contains(@class,'Modal_modal__')]//button)[1]",
    )
