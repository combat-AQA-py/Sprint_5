from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators
from data.data import Urls


class TestConstructor:

    def _open_and_click_tab(self, driver, tab, header):
        """
        Общий шаг: открываем главную, кликаем по вкладке раздела
        и дожидаемся появления его заголовка.
        """
        driver.get(Urls.URL_MAIN)
        wait = WebDriverWait(driver, 10)

        # На холодной странице вкладку может перехватить дорисовывающийся
        # контейнер ингредиентов — кликаем через JavaScript
        tab_element = wait.until(EC.visibility_of_element_located(tab))
        driver.execute_script("arguments[0].click();", tab_element)

        # Проверяем, что заголовок раздела появился
        wait.until(EC.visibility_of_element_located(header))

    def test_go_to_buns_section(self, driver):
        """
        Сценарий: переход к разделу «Булки».
        Ожидаемый результат: активна вкладка «Булки», виден заголовок «Булки».
        """
        self._open_and_click_tab(driver, MainPageLocators.BUNS_TAB, MainPageLocators.BUNS_HEADER)

    def test_go_to_sauces_section(self, driver):
        """
        Сценарий: переход к разделу «Соусы».
        Ожидаемый результат: активна вкладка «Соусы», виден заголовок «Соусы».
        """
        self._open_and_click_tab(driver, MainPageLocators.SAUCES_TAB, MainPageLocators.SAUCES_HEADER)

    def test_go_to_fillings_section(self, driver):
        """
        Сценарий: переход к разделу «Начинки».
        Ожидаемый результат: активна вкладка «Начинки», виден заголовок «Начинки».
        """
        self._open_and_click_tab(driver, MainPageLocators.FILLINGS_TAB, MainPageLocators.FILLINGS_HEADER)