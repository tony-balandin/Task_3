from selenium.webdriver.common.by import By


class MainPageLocators:
    MAIN_TITLE = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")

    # Карточки ингредиентов. Классы имеют hash-суффиксы, поэтому ищем по префиксу.
    # Привязка к href нестабильна (может быть относительным/абсолютным и отличаться по роуту).
    INGREDIENT_CARD = (
        By.XPATH,
        "//section[contains(@class,'BurgerIngredients_ingredients')]//a[contains(@class,'BurgerIngredient_ingredient')]",
    )

    INGREDIENT_DETAILS_MODAL = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal')]//h2[normalize-space()='Детали ингредиента']",
    )

    # First ingredient card from "Соусы" section (used as a stable non-bun ingredient)
    SAUCE_FIRST_INGREDIENT_CARD = (
        By.XPATH,
        "//h2[normalize-space()='Соусы']/following-sibling::ul[1]"
        "//a[contains(@class,'BurgerIngredient_ingredient')][1]",
    )
    INGREDIENT_NAME_IN_MODAL = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal')]//h2/following-sibling::p",
    )

    # Constructor drop target
    # Вёрстка/текст плейсхолдера для булок меняется, поэтому НЕ привязываемся к строке
    # "Перетащите булочку сюда". Самая стабильная цель для drop — секция конструктора.
    CONSTRUCTOR_DROP_ZONE_MIDDLE = (
        By.XPATH,
        "//section[contains(@class,'BurgerConstructor_basket')]",
    )
    # Container that holds constructor items (ul in current markup; keep fallback to div)
    CONSTRUCTOR_INGREDIENTS_CONTAINER = (
        By.XPATH,
        "//*[self::ul or self::div][contains(@class,'BurgerConstructor_basket__list') or contains(@class,'BurgerConstructor_basket__list__')]",
    )
    # Any constructor item after successful drag-n-drop
    # Любой элемент в конструкторе после успешного drag-n-drop.
    # В зависимости от сборки классы могут быть:
    # - constructor-element__* (старый общий стиль)
    # - BurgerConstructor_constructor__element__*
    # - BurgerConstructor_constructorElement__*
    CONSTRUCTOR_ITEM = (
        By.XPATH,
        "//*[self::li or self::div][contains(@class,'constructor-element') or contains(@class,'BurgerConstructor_constructor__element') or contains(@class,'BurgerConstructor_constructorElement')]",
    )

    ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")
    ORDER_NUMBER = (
        By.XPATH,
        "//h2[contains(@class,'Modal_modal__title') and string-length(normalize-space(text()))>0]",
    )

    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти в аккаунт']")

    # Значение счётчика на карточке ингредиента.
    INGREDIENT_COUNTER = (By.XPATH, ".//*[contains(@class,'counter_counter__num')]" )

    # Название ингредиента внутри карточки.
    # В актуальной вёрстке имя ингредиента лежит в <p> с классом BurgerIngredient_ingredient__text__<hash>.
    # Используем префикс, чтобы локатор работал при смене hash-суффикса, но при этом остаётся однозначным
    # внутри конкретной карточки ингредиента.
    INGREDIENT_NAME = (By.XPATH, ".//p[contains(@class,'BurgerIngredient_ingredient__text')]")

