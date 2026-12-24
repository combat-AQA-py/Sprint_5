
# ==========================================
# Адреса страниц сервиса Stellar Burgers
# ==========================================

class Urls:
    # Базовый адрес сервиса
    BASE = "https://stellarburgers.education-services.ru/"

    # Главная страница и страница «Конструктор»
    URL_MAIN = f"{BASE}"

    # Ссылка на страницу входа (она же «Личный кабинет» для неавторизованного)
    URL_LOGIN = f"{BASE}login"

    # Ссылка формы «Личный кабинет» -> Профиль
    URL_PROFILE = f"{BASE}account/profile"

    # Ссылка на страницу истории заказов
    URL_ORDER_HISTORY = f"{BASE}account/order-history"

    # Ссылка на страницу регистрации
    URL_REGISTER = f"{BASE}register"

    # Ссылка на страницу восстановления пароля
    URL_FORGOT_PASSWORD = f"{BASE}forgot-password"

    # Ссылка на ленту заказов
    URL_FEED = f"{BASE}feed"