import logging
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from locators import (
    MainPageLocators,
    LoginPageLocators,
    RegistrationPageLocators,
    ProfilePageLocators,
)
from data.data import Urls
from generators import Generators

logger = logging.getLogger(__name__)


@pytest.fixture
def driver():
    """
    Фикстура браузера: открывает Chrome на главной странице сервиса
    и закрывает его после теста.
    """
    options = Options()
    options.add_argument("--window-size=1920,1080")
    # Если тесты нестабильны или запускаются в CI, раскомментируем:
    # options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    driver.get(Urls.URL_MAIN)
    # Ждём загрузки главной: появился элемент интерфейса
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.LOGIN_IN_ACCOUNT_BUTTON))
    yield driver
    driver.quit()


@pytest.fixture
def registered_user(request, driver):
    """
    Предусловие: новый пользователь зарегистрирован через UI.
    Возвращает кортеж (имя, email, пароль).
    """
    name, email, password = Generators.generate_credentials()

    driver.get(Urls.URL_REGISTER)

    # Дожидаемся готовности формы регистрации
    wait = WebDriverWait(driver, 30)
    wait.until(EC.element_to_be_clickable(RegistrationPageLocators.NAME_INPUT))

    # Заполняем форму регистрации
    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)

    # Нажимаем «Зарегистрироваться»
    driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

    # Успех — это ИЛИ редирект на /login, ИЛИ появившаяся форма входа
    try:
        wait.until(
            EC.any_of(
                EC.url_contains("/login"),
                EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON),
            ),
            message="После регистрации нет редиректа на /login и не появилась форма входа",
        )
    except TimeoutException:
        # Диагностика: логируем, где мы реально находимся, и сохраняем скриншот
        logger.error(
            "Регистрация не подтверждена. URL: %s, заголовок: %s",
            driver.current_url,
            driver.title,
        )
        driver.save_screenshot(f"registration_fail_{request.node.name}.png")
        raise

    return name, email, password


@pytest.fixture
def login(driver, registered_user):
    """
    Предусловие: пользователь зарегистрирован и вошёл в аккаунт.
    Возвращает кортеж (driver, имя, email, пароль).
    """
    name, email, password = registered_user

    # После регистрации сервис сам перевёл нас на страницу входа
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    # Дожидаемся загрузки главной: появилась кнопка «Оформить заказ»
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

    return driver, name, email, password


@pytest.fixture
def logout(login):
    """
    Завершающее действие: выходит из аккаунта через личный кабинет.
    Используем в тестах, где после проверок нужно покинуть аккаунт.
    """
    driver = login[0]

    driver.find_element(*MainPageLocators.ACCOUNT_LINK).click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
    driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

    # Дожидаемся, пока снова откроется форма входа
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
    return driver