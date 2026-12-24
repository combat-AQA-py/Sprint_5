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

    def wait_main_page(self, driver):
        """Ожидание загрузки главной страницы после входа."""
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

    def assert_user_logged_in(self, driver):
        """
        Проверка авторизации: пользователь на главной,
        кнопка «Войти в аккаунт» сменилась на «Оформить заказ».
        """
        self.wait_main_page(driver)
        assert driver.current_url == Urls.URL_MAIN, (
            f"После входа ожидается главная страница, фактически: {driver.current_url}"
        )
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed(), (
            "После входа не отображается кнопка «Оформить заказ»"
        )

    def test_login_by_main_page_button(self, driver, registered_user):
        """
        Сценарий: вход через кнопку «Войти в аккаунт» на главной странице.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        _, email, password = registered_user

        # возвращаемся на главную, где живёт кнопка «Войти в аккаунт»
        driver.get(Urls.URL_MAIN)

        # element_to_be_clickable сам переищет элемент, даже если DOM перерисовался
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_IN_ACCOUNT_BUTTON)).click()

        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.assert_user_logged_in(driver)

    def test_login_by_profile_link(self, driver, registered_user):
        """
        Сценарий: вход через кнопку «Личный кабинет» в шапке.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        _, email, password = registered_user

        driver.find_element(*MainPageLocators.ACCOUNT_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.assert_user_logged_in(driver)

    def test_login_by_registration_form_button(self, driver, registered_user):
        """
        Сценарий: вход через кнопку «Войти» в форме регистрации.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        _, email, password = registered_user

        driver.get(Urls.URL_REGISTER)
        driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.assert_user_logged_in(driver)

    def test_login_by_password_recovery_button(self, driver, registered_user):
        """
        Сценарий: вход через кнопку «Войти» в форме восстановления пароля.
        Ожидаемый результат: пользователь авторизован и оказался на главной.
        """
        _, email, password = registered_user

        driver.get(Urls.URL_FORGOT_PASSWORD)
        driver.find_element(*PasswordRecoveryPageLocators.LOGIN_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        self.assert_user_logged_in(driver)