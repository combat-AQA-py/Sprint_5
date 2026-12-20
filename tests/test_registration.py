import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import RegistrationPageLocators, LoginPageLocators
from data.data import Urls
from generators import Generators


class TestRegistration:

    def test_successful_registration(self, driver):
        """
        Сценарий: успешная регистрация нового пользователя.
        Ожидаемый результат: форма отправлена, страница переходит на вход.
        """
        # 1. Переходим на страницу регистрации
        driver.get(Urls.URL_REGISTER)

        # 2. Генерируем уникальные данные
        name, email, password = Generators.generate_credentials()

        wait = WebDriverWait(driver, 5)

        # 3. Заполняем форму
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)

        # 4. Нажимаем кнопку «Зарегистрироваться»
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        # 5. Проверяем, что перешли на страницу входа (URL совпадает и видна кнопка «Войти»)
        wait.until(EC.url_to_be(Urls.URL_LOGIN))
        wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))

        assert driver.current_url == Urls.URL_LOGIN, "После регистрации не произошло перенаправление на страницу входа"

    def test_registration_with_short_password(self, driver):
        """
        Сценарий: попытка регистрации с паролем из 5 символов.
        Ожидаемый результат: появляется ошибка «Некорректный пароль».
        """
        driver.get(Urls.URL_REGISTER)

        name, email, _ = Generators.generate_credentials()
        short_password = Generators.generate_short_password()

        wait = WebDriverWait(driver, 5)

        # Заполняем поля
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(short_password)

        # Нажимаем «Зарегистрироваться»
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        # Ждём появления сообщения об ошибке
        wait.until(EC.visibility_of_element_located(RegistrationPageLocators.PASSWORD_ERROR_MESSAGE))
        
        error_element = driver.find_element(*RegistrationPageLocators.PASSWORD_ERROR_MESSAGE)

        assert error_element.text == "Некорректный пароль", "Не отобразилось сообщение об ошибке при коротком пароле"