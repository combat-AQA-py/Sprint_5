from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка «Личный кабинет» в шапке
    ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']")

    # Кнопка «Войти в аккаунт» на главной для неавторизованного
    LOGIN_IN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")

    # Кнопка «Оформить заказ» (видна только авторизованному)
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Кнопка «Конструктор» в шапке
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")

    # Логотип Stellar Burgers в шапке
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")

    # Вкладка «Булки» и заголовок раздела
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::*")
    BUNS_HEADER = (By.XPATH, "//h2[text()='Булки']")

    # Вкладка «Соусы» и заголовок раздела
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::*")
    SAUCES_HEADER = (By.XPATH, "//h2[text()='Соусы']")

    # Вкладка «Начинки» и заголовок раздела
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::*")
    FILLINGS_HEADER = (By.XPATH, "//h2[text()='Начинки']")

    # Активная вкладка раздела: у активной вкладки есть класс tab_type_current
    BUNS_ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_type_current') and .//span[text()='Булки']]")
    SAUCES_ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_type_current') and .//span[text()='Соусы']]")
    FILLINGS_ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_type_current') and .//span[text()='Начинки']]")


class LoginPageLocators:
    # Заголовок формы «Вход»
    LOGIN_HEADER = (By.XPATH, "//h2[text()='Вход']")

    # Кнопка «Войти» (в форме входа)
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")

    # Поле «Email»
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']//parent::*/input[@type='text' and @name='name']")

    # Поле «Пароль»
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and @name='Пароль']")


class RegistrationPageLocators:
    # Поле «Имя»
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']//parent::*/input[@type='text' and @name='name']")

    # Поле «Email»
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']//parent::*/input[@type='text' and @name='name']")

    # Поле «Пароль»
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and @name='Пароль']")

    # Кнопка «Зарегистрироваться»
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")

    # Сообщение об ошибке под полем пароля (Некорректный пароль)
    PASSWORD_ERROR_MESSAGE = (By.XPATH, "//p[contains(@class, 'input__error') and text()='Некорректный пароль']")

    # Ссылка «Войти» под формой регистрации
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class PasswordRecoveryPageLocators:
    # Ссылка «Войти» со страницы восстановления пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")

    # Поле «Email» на форме восстановления (в разметке у него тоже name='name', различаем по label)
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']//parent::*/input[@type='text' and @name='name']")

    # Кнопка «Восстановить»
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")


class ProfilePageLocators:
    # Кнопка «Выход» в меню личного кабинета
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

    # Кнопка «Профиль» в меню личного кабинета
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")

    # Кнопка «История заказов» в меню личного кабинета
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")