import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import MainPageLocators, LoginLocators, ProfileLocators
from data import TestData
from helpers import login_registered_user, REGISTERED_EMAIL, REGISTERED_PASSWORD


class TestLogin:
    
    def test_login_from_main_page(self, driver):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        # Клик по кнопке "Войти в аккаунт"
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        
        # Заполнение формы данными зарегистрированного пользователя
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(REGISTERED_EMAIL)
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(REGISTERED_PASSWORD)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        
        # Проверка, что вход выполнен (кнопка "Оформить заказ" появилась)
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()
    
    def test_login_from_personal_account_button(self, driver):
        """Вход через кнопку «Личный кабинет»"""
        # Клик по кнопке "Личный кабинет"
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        # Заполнение формы данными зарегистрированного пользователя
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(REGISTERED_EMAIL)
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(REGISTERED_PASSWORD)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        
        # Проверка входа
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.current_url == TestData.BASE_URL
    
    def test_login_from_registration_page(self, driver):
        """Вход через кнопку в форме регистрации"""
        # Переход на страницу регистрации
        driver.get(TestData.REGISTER_URL)
        
        # Клик по ссылке "Войти"
        login_link = WebDriverWait(driver, 8).until(
            EC.element_to_be_clickable((By.XPATH, ".//a[text()='Войти']"))
        )
        login_link.click()
        
        # Заполнение формы данными зарегистрированного пользователя
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(REGISTERED_EMAIL)
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(REGISTERED_PASSWORD)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        
        # Проверка входа
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()
    
    def test_login_from_forgot_password_page(self, driver):
        """Вход через кнопку в форме восстановления пароля"""
        # Переход на страницу восстановления пароля
        driver.get(TestData.FORGOT_PASSWORD_URL)
        
        # Клик по ссылке "Войти"
        login_link = WebDriverWait(driver, 8).until(
            EC.element_to_be_clickable((By.XPATH, ".//a[text()='Войти']"))
        )
        login_link.click()
        
        # Заполнение формы данными зарегистрированного пользователя
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(REGISTERED_EMAIL)
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(REGISTERED_PASSWORD)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        
        # Проверка входа
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()