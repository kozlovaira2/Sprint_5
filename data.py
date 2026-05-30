class TestData:
    # URL страниц
    BASE_URL = "https://stellarburgers.education-services.ru/"
    LOGIN_URL = f"{BASE_URL}login"
    REGISTER_URL = f"{BASE_URL}register"
    FORGOT_PASSWORD_URL = f"{BASE_URL}forgot-password"
    PROFILE_URL = f"{BASE_URL}account/profile"
    
    # Данные пользователя
    DEFAULT_NAME = "Тестовый Пользователь"
    
    # Пароли
    VALID_PASSWORD = "123456"
    INVALID_PASSWORD = "12345"  # Меньше 6 символов
    MIN_PASSWORD = "123456"  # Минимальный допустимый пароль
    MAX_PASSWORD = "1234567890"
    
    # Сообщения об ошибках
    INVALID_PASSWORD_ERROR = "Некорректный пароль"