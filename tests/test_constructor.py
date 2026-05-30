import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators
from data import TestData


class TestConstructor:
    
    def test_switch_to_buns_section(self, driver):
        """Переход к разделу «Булки»"""
        # Открыть главную страницу
        driver.get(TestData.BASE_URL)
        
        # Клик по разделу "Начинки" для переключения
        driver.find_element(*MainPageLocators.FILLINGS_SECTION).click()
        
        # Клик по разделу "Булки"
        driver.find_element(*MainPageLocators.BUNS_SECTION).click()
        
        # Проверка, что раздел "Булки" активен
        active_section = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(MainPageLocators.ACTIVE_SECTION)
        )
        assert "Булки" in active_section.text
    
    def test_switch_to_sauces_section(self, driver):
        """Переход к разделу «Соусы»"""
        driver.get(TestData.BASE_URL)
        
        # Клик по разделу "Соусы"
        driver.find_element(*MainPageLocators.SAUCES_SECTION).click()
        
        # Проверка, что раздел "Соусы" активен
        active_section = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(MainPageLocators.ACTIVE_SECTION)
        )
        assert "Соусы" in active_section.text
    
    def test_switch_to_fillings_section(self, driver):
        """Переход к разделу «Начинки»"""
        driver.get(TestData.BASE_URL)
        
        # Клик по разделу "Начинки"
        driver.find_element(*MainPageLocators.FILLINGS_SECTION).click()
        
        # Проверка, что раздел "Начинки" активен
        active_section = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(MainPageLocators.ACTIVE_SECTION)
        )
        assert "Начинки" in active_section.text