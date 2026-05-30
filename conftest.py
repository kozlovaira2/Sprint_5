import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from helpers import REGISTERED_EMAIL, REGISTERED_PASSWORD, REGISTERED_NAME


@pytest.fixture
def driver():
    """Фикстура для создания драйвера браузера"""
    options = Options()
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    
    driver.get("https://stellarburgers.education-services.ru")
    yield driver
    driver.quit()


@pytest.fixture
def registered_user_data():
    """Фикстура с данными зарегистрированного пользователя"""
    return {
        "email": REGISTERED_EMAIL,
        "password": REGISTERED_PASSWORD,
        "name": REGISTERED_NAME
    }