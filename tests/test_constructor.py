from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators
from data.data import Urls


class TestConstructor:

    def _open_and_click_tab(self, driver, tab):
        """
        Общий шаг: открываем главную и кликаем по вкладке раздела.
        Возвращает настроенный wait для последующих проверок в тестах.
        """
        driver.get(Urls.URL_MAIN)
        wait = WebDriverWait(driver, 10)
        # element_to_be_clickable сам переищет элемент, даже если DOM перерисовался
        wait.until(EC.element_to_be_clickable(tab))
        tab_element = driver.find_element(*tab)
        # На холодной странице вкладку может перехватить дорисовывающийся
        # контейнер ингредиентов — кликаем через JavaScript
        driver.execute_script("arguments[0].click();", tab_element)
        return wait

    def test_go_to_buns_section(self, driver):
        """
        Сценарий: переход к разделу «Булки».
        Ожидаемый результат: активна вкладка «Булки», виден заголовок «Булки».
        """
        wait = self._open_and_click_tab(driver, MainPageLocators.BUNS_TAB)

        # Дожидаемся, что вкладка перешла в активное состояние
        active_tab = wait.until(
            EC.visibility_of_element_located(MainPageLocators.BUNS_ACTIVE_TAB))
        assert active_tab.is_displayed(), \
            "Вкладка «Булки» не стала активной после клика"

        # Проверяем, что заголовок раздела правильный
        header = wait.until(
            EC.visibility_of_element_located(MainPageLocators.BUNS_HEADER))
        assert header.text == "Булки", \
            f"Ожидался заголовок «Булки», получен: «{header.text}»"

    def test_go_to_sauces_section(self, driver):
        """
        Сценарий: переход к разделу «Соусы».
        Ожидаемый результат: активна вкладка «Соусы», виден заголовок «Соусы».
        """
        wait = self._open_and_click_tab(driver, MainPageLocators.SAUCES_TAB)

        # Дожидаемся, что вкладка перешла в активное состояние
        active_tab = wait.until(
            EC.visibility_of_element_located(MainPageLocators.SAUCES_ACTIVE_TAB))
        assert active_tab.is_displayed(), \
            "Вкладка «Соусы» не стала активной после клика"

        # Проверяем, что заголовок раздела правильный
        header = wait.until(
            EC.visibility_of_element_located(MainPageLocators.SAUCES_HEADER))
        assert header.text == "Соусы", \
            f"Ожидался заголовок «Соусы», получен: «{header.text}»"

    def test_go_to_fillings_section(self, driver):
        """
        Сценарий: переход к разделу «Начинки».
        Ожидаемый результат: активна вкладка «Начинки», виден заголовок «Начинки».
        """
        wait = self._open_and_click_tab(driver, MainPageLocators.FILLINGS_TAB)

        # Дожидаемся, что вкладка перешла в активное состояние
        active_tab = wait.until(
            EC.visibility_of_element_located(MainPageLocators.FILLINGS_ACTIVE_TAB))
        assert active_tab.is_displayed(), \
            "Вкладка «Начинки» не стала активной после клика"

        # Проверяем, что заголовок раздела правильный
        header = wait.until(
            EC.visibility_of_element_located(MainPageLocators.FILLINGS_HEADER))
        assert header.text == "Начинки", \
            f"Ожидался заголовок «Начинки», получен: «{header.text}»"