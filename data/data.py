
import random
import string
import time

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

# ==========================================
# Генераторы тестовых данных логина и пароля
# ==========================================

class Generators:
    # Базовые части для формирования email
    NAME = "test"
    SURNAME = "testov"
    COHORT_NUMBER = 1999
    EMAIL_DOMAIN = "yandex.ru"

    # Минимальная длина пароля
    MIN_PASSWORD_LENGTH = 6

    # Длина некорректного пароля для негативного теста
    SHORT_PASSWORD_LENGTH = 5

    @staticmethod
    def _get_timestamp_suffix():
        """
        Возвращает последние 3 цифры текущего времени в секундах.
        Гарантирует уникальность даже при множественных запусках в рамках одной секунды.
        """
        return str(int(time.time()))[-3:]

    @staticmethod
    def generate_email():
        """
        Генерирует уникальный email в формате:
        имя_фамилия_номер_когорты_таймстамп@домен
        Пример: test_testov_1999_123@yandex.ru
        """
        timestamp = Generators._get_timestamp_suffix()
        tail = random.randint(100, 999)
        return (f"{Generators.NAME}_{Generators.SURNAME}_{Generators.COHORT_NUMBER}"
                f"_{timestamp}_{tail}@{Generators.EMAIL_DOMAIN}")

    @staticmethod
    def generate_password():
        """
        Генерирует случайный пароль из букв и цифр.
        Длина — от MIN_PASSWORD_LENGTH до 12 символов (чтобы уйти от пограничных ситуаций).
        """
        alphabet = string.ascii_letters + string.digits
        length = random.randint(Generators.MIN_PASSWORD_LENGTH, 12)
        return "".join(random.choices(alphabet, k=length))

    @staticmethod
    def generate_short_password():
        """
        Генерирует заведомо некорректный пароль длиной 5 символов.
        Используется для проверки ошибки «Некорректный пароль».
        """
        alphabet = string.ascii_letters + string.digits
        return "".join(random.choices(alphabet, k=Generators.SHORT_PASSWORD_LENGTH))

    @staticmethod
    def generate_credentials():
        """
        Возвращает кортеж (имя, email, password) для регистрации и последующего входа.
        Значения генерируются заново при каждом вызове.
        """
        return Generators.NAME, Generators.generate_email(), Generators.generate_password()