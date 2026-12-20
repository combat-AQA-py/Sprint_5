import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators, ProfilePageLocators, LoginPageLocators
from data.data import Urls


class TestProfile:

    def test_go_to_profile_by_account_link(self, login):
        """
        Сценарий: переход в личный кабинет по клику на «Личный кабинет» в шапке.
        Ожидаемый результат: открылась страница профиля, в меню виден пункт «Профиль».
        """
        driver, name, email, password = login

        driver.find_element(*MainPageLocators.ACCOUNT_LINK).click()

        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))

        assert driver.current_url == Urls.URL_PROFILE, \
            f"Ожидался URL {Urls.URL_PROFILE}, а открыт {driver.current_url}"

    def test_go_to_constructor_by_header_button(self, login):
        """
        Сценарий: переход в конструктор по клику на «Конструктор» в шапке.
        Ожидаемый результат: открылась главная страница с конструктором.
        """
        driver, name, email, password = login

        # Сначала уходим в профиль, чтобы переход «Конструктор» был осмысленным
        driver.find_element(*MainPageLocators.ACCOUNT_LINK).click()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))

        # Теперь возвращаемся в конструктор из профиля
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

        assert driver.current_url == Urls.URL_MAIN, \
            f"Ожидался URL {Urls.URL_MAIN}, а открыт {driver.current_url}"

    def test_go_to_constructor_by_logo(self, login):
        """
        Сценарий: переход в конструктор по клику на логотип Stellar Burgers.
        Ожидаемый результат: открылась главная страница с конструктором.
        """
        driver, name, email, password = login

        # Сначала уходим в профиль
        driver.find_element(*MainPageLocators.ACCOUNT_LINK).click()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))

        # Клик по логотипу возвращает на главную
        driver.find_element(*MainPageLocators.LOGO).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

        assert driver.current_url == Urls.URL_MAIN, \
            f"Ожидался URL {Urls.URL_MAIN}, а открыт {driver.current_url}"

    def test_logout_from_profile(self, login):
        """
        Сценарий: выход из аккаунта по кнопке «Выход» в личном кабинете.
        Ожидаемый результат: пользователь разлогинен, открыта форма входа.
        """
        driver, name, email, password = login

        driver.find_element(*MainPageLocators.ACCOUNT_LINK).click()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(ProfilePageLocators.LOGOUT_BUTTON))

        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

        # После выхода должна появиться форма входа — заголовок «Вход» берём из LoginPageLocators
        wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_HEADER))

        assert driver.current_url == Urls.URL_LOGIN, \
            f"После выхода ожидался URL {Urls.URL_LOGIN}, а открыт {driver.current_url}"