import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import RegistrationLocators, LoginLocators, MainPageLocators
from data import TestData
from helpers import generate_user_data


class TestRegistration:
    
    def test_successful_registration(self, driver):
        """Успешная регистрация с валидными данными (новый пользователь)"""
        email, password, name = generate_user_data()
        
        # Клик по кнопке "Войти в аккаунт"
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        
        # Клик по ссылке "Зарегистрироваться"
        WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable(LoginLocators.REGISTER_LINK)
        ).click()
        
        # Заполнение формы
        driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()
        
        # Проверка, что открылась страница входа
        WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(LoginLocators.LOGIN_BUTTON)
        )
        assert driver.current_url == TestData.LOGIN_URL
    
    def test_registration_invalid_password_error(self, driver):
        """Ошибка при регистрации с паролем меньше 6 символов"""
        email, password, name = generate_user_data()
        password = TestData.INVALID_PASSWORD
        
        # Клик по кнопке "Войти в аккаунт"
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        
        # Клик по ссылке "Зарегистрироваться"
        WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable(LoginLocators.REGISTER_LINK)
        ).click()
        
        # Заполнение формы
        driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()
        
        # Проверка появления сообщения об ошибке
        error_message = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located(RegistrationLocators.ERROR_MESSAGE)
        )
        assert error_message.is_displayed()
        assert TestData.INVALID_PASSWORD_ERROR in error_message.text