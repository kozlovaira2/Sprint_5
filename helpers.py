import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import RegistrationLocators, LoginLocators, MainPageLocators
from data import TestData


# Конкретные данные зарегистрированного пользователя
REGISTERED_EMAIL = "irinakozlova45555@yandex.ru"
REGISTERED_PASSWORD = "123456"
REGISTERED_NAME = "Ирина Козлова"


def get_registered_user_data():
    """Возвращает данные зарегистрированного пользователя"""
    return {
        "email": REGISTERED_EMAIL,
        "password": REGISTERED_PASSWORD,
        "name": REGISTERED_NAME
    }


def generate_unique_email():
    """Генерация уникального email для новых регистраций"""
    first_name = "ivan"
    last_name = "petrov"
    cohort = "45"
    random_digits = ''.join(random.choices(string.digits, k=3))
    email = f"{first_name}_{last_name}_{cohort}_{random_digits}@test.ru"
    return email


def generate_user_data():
    """Генерация данных для новой регистрации"""
    email = generate_unique_email()
    password = TestData.VALID_PASSWORD
    name = f"User_{''.join(random.choices(string.ascii_letters, k=5))}"
    return email, password, name


def register_new_user(driver, email, password, name):
    """Регистрация нового пользователя"""
    # Клик по кнопке "Войти в аккаунт" на главной
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON_MAIN)
    )
    login_button.click()
    
    # Клик по ссылке "Зарегистрироваться"
    register_link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(LoginLocators.REGISTER_LINK)
    )
    register_link.click()
    
    # Заполнение формы регистрации
    name_input = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located(RegistrationLocators.NAME_INPUT)
    )
    name_input.send_keys(name)
    
    email_input = driver.find_element(*RegistrationLocators.EMAIL_INPUT)
    email_input.send_keys(email)
    
    password_input = driver.find_element(*RegistrationLocators.PASSWORD_INPUT)
    password_input.send_keys(password)
    
    # Нажатие кнопки регистрации
    register_button = driver.find_element(*RegistrationLocators.REGISTER_BUTTON)
    register_button.click()


def login_registered_user(driver):
    """Вход уже зарегистрированного пользователя (irinakozlova45555@yandex.ru)"""
    # Клик по кнопке "Войти в аккаунт"
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON_MAIN)
    )
    login_button.click()
    
    # Заполнение формы входа данными пользователя
    email_input = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located(LoginLocators.EMAIL_INPUT)
    )
    email_input.send_keys(REGISTERED_EMAIL)
    
    password_input = driver.find_element(*LoginLocators.PASSWORD_INPUT)
    password_input.send_keys(REGISTERED_PASSWORD)
    
    # Нажатие кнопки "Войти"
    login_submit = driver.find_element(*LoginLocators.LOGIN_BUTTON)
    login_submit.click()


def login_user(driver, email, password):
    """Вход пользователя с произвольными данными"""
    # Клик по кнопке "Войти в аккаунт"
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON_MAIN)
    )
    login_button.click()
    
    # Заполнение формы входа
    email_input = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located(LoginLocators.EMAIL_INPUT)
    )
    email_input.send_keys(email)
    
    password_input = driver.find_element(*LoginLocators.PASSWORD_INPUT)
    password_input.send_keys(password)
    
    # Нажатие кнопки "Войти"
    login_submit = driver.find_element(*LoginLocators.LOGIN_BUTTON)
    login_submit.click()