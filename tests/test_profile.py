import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginLocators, ProfileLocators
from data import TestData
from helpers import login_registered_user, REGISTERED_EMAIL, REGISTERED_PASSWORD


class TestProfile:
    
    def test_go_to_personal_account(self, driver):
        """Переход в личный кабинет по клику"""
        # Выполняем вход зарегистрированным пользователем
        login_registered_user(driver)
        
        # Клик по "Личный кабинет"
        WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        ).click()
        
        # Проверка, что открылась страница профиля
        WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(ProfileLocators.PROFILE_LINK)
        )
        assert driver.current_url == TestData.PROFILE_URL
    
    def test_go_from_profile_to_constructor_by_button(self, driver):
        """Переход из личного кабинета в конструктор по кнопке «Конструктор»"""
        # Выполняем вход зарегистрированным пользователем
        login_registered_user(driver)
        
        # Переход в личный кабинет
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(ProfileLocators.PROFILE_LINK)
        )
        
        # Клик по "Конструктор"
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        
        # Проверка, что открылась главная страница
        WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.current_url == TestData.BASE_URL
    
    def test_go_from_profile_to_constructor_by_logo(self, driver):
        """Переход из личного кабинета в конструктор по логотипу Stellar Burgers"""
        # Выполняем вход зарегистрированным пользователем
        login_registered_user(driver)
        
        # Переход в личный кабинет
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(ProfileLocators.PROFILE_LINK)
        )
        
        # Клик по логотипу
        driver.find_element(*MainPageLocators.LOGO).click()
        
        # Проверка, что открылась главная страница
        WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.current_url == TestData.BASE_URL
    
    def test_logout_from_account(self, driver):
        """Выход из аккаунта по кнопке «Выйти»"""
        # Выполняем вход зарегистрированным пользователем
        login_registered_user(driver)
        
        # Переход в личный кабинет
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        # Клик по кнопке "Выход"
        WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable(ProfileLocators.LOGOUT_BUTTON)
        ).click()
        
        # Проверка, что открылась страница входа
        WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(LoginLocators.LOGIN_BUTTON)
        )
        assert driver.current_url == TestData.LOGIN_URL