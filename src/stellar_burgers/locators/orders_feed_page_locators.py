from selenium.webdriver.common.by import By


class OrdersFeedLocators:
    # Карточка заказа в ленте. Классы имеют hash-суффиксы, поэтому ищем по префиксу.
    # Берём первую карточку в списке, а не ссылку в хедере.
    ORDER_CARD = (
        By.XPATH,
        "(//main//a[contains(@class,'OrderHistory_link') and contains(@href,'/feed')])[1]",
    )

    ORDER_MODAL = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal')]//h2[contains(@class,'Modal_modal__title') and contains(@class,'text_type_digits-large')]",
    )

    ORDERS_COUNTER_TOTAL = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']/following-sibling::p",
    )
    ORDERS_COUNTER_TODAY = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p",
    )

    # Names used by OrdersFeedPage
    COUNTER_TOTAL = ORDERS_COUNTER_TOTAL
    COUNTER_TODAY = ORDERS_COUNTER_TODAY

    ORDERS_IN_WORK = (
        By.XPATH,
        "//ul[contains(@class,'OrderFeed_orderList')][1]//li[contains(@class,'OrderFeed_orderListItem')]",
    )

    # Numbers inside "В работе" list ("In progress").
    # Use structural selectors (CSS-modules classes are hashed).
    IN_PROGRESS_NUMBERS = (
        By.XPATH,
        "//ul[contains(@class,'OrderFeed_orderList')][1]//li",
    )

    # Numbers inside "Готовы" list ("Done").
    DONE_NUMBERS = (
        By.XPATH,
        "//ul[contains(@class,'OrderFeed_orderList')][2]//li",
    )

    # All order numbers rendered in feed cards.
    ORDER_NUMBERS_IN_CARDS = (
        By.XPATH,
        "//main//a[contains(@class,'OrderHistory_link') and contains(@href,'/feed')]//p[contains(@class,'text_type_digits-default')]",
    )
