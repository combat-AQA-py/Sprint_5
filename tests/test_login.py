import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import (
    MainPageLocators,
    LoginPageLocators,
    RegistrationPageLocators,
    PasswordRecoveryPageLocators,
)
from data.data import Urls


class TestLogin:

    @pytest.fixture(autouse=True)
    def user(self, registered_user):
        """Каждому тесту входа нужен зарегистрированный пользователь."""
        self.name, self.email, self.password = registered_user

    def wait_main_page(self, driver):
        """Ожидание загрузки главной страницы после входа."""
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.current_url == Urls.URL_MAIN, \
            "После входа пользователь должен оказаться на главной странице"

    def test_login_by_main_page_button(self, driver):
        """
        Сценарий: вход через кнопку «Войти в аккаунт» на главной странице.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        # После фикстуры registered_user браузер стоит на /login —
        # возвращаемся на главную, где живёт кнопка «Войти в аккаунт»
        driver.get(Urls.URL_MAIN)
        
        # element_to_be_clickable сам переищет элемент, даже если DOM перерисовался
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_IN_ACCOUNT_BUTTON)).click()

        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(self.email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(self.password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.wait_main_page(driver)

    def test_login_by_profile_link(self, driver):
        """
        Сценарий: вход через кнопку «Личный кабинет» в шапке.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        driver.find_element(*MainPageLocators.ACCOUNT_LINK).click()

        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(self.email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(self.password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.wait_main_page(driver)

    def test_login_by_registration_form_button(self, driver):
        """
        Сценарий: вход через кнопку «Войти» в форме регистрации.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        driver.get(Urls.URL_REGISTER)

        driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()

        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(self.email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(self.password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.wait_main_page(driver)

    def test_login_by_password_recovery_button(self, driver):
        """
        Сценарий: вход через кнопку «Войти» в форме восстановления пароля.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        driver.get(Urls.URL_FORGOT_PASSWORD)

        driver.find_element(*PasswordRecoveryPageLocators.LOGIN_LINK).click()

        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(self.email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(self.password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.wait_main_page(driver)