from selenium.webdriver.common.by import By


class RegistrationLocators:
    # Форма регистрации
    NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")  # Поле ввода имени
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")  # Поле ввода email
    PASSWORD_INPUT = (By.XPATH, ".//input[@name='Пароль']")  # Поле ввода пароля
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")  # Кнопка регистрации
    ERROR_MESSAGE = (By.XPATH, ".//p[@class='input__error text_type_main-default']")  # Сообщение об ошибке


class LoginLocators:
    # Форма входа
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")  # Поле email
    PASSWORD_INPUT = (By.XPATH, ".//input[@name='Пароль']")  # Поле пароля
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")  # Кнопка "Войти"
    REGISTER_LINK = (By.XPATH, ".//a[text()='Зарегистрироваться']")  # Ссылка на регистрацию
    FORGOT_PASSWORD_LINK = (By.XPATH, ".//a[text()='Восстановить пароль']")  # Ссылка восстановления


class MainPageLocators:
    # Главная страница
    LOGIN_BUTTON_MAIN = (By.XPATH, ".//button[text()='Войти в аккаунт']")  # Кнопка "Войти в аккаунт"
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']")  # Кнопка "Личный кабинет"
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']")  # Кнопка "Конструктор"
    LOGO = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']")  # Логотип Stellar Burgers
    PLACE_ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")  # Кнопка оформления заказа
    
    # Разделы конструктора
    BUNS_SECTION = (By.XPATH, ".//span[text()='Булки']/parent::div")  # Раздел "Булки"
    SAUCES_SECTION = (By.XPATH, ".//span[text()='Соусы']/parent::div")  # Раздел "Соусы"
    FILLINGS_SECTION = (By.XPATH, ".//span[text()='Начинки']/parent::div")  # Раздел "Начинки"
    
    # Активные разделы
    ACTIVE_SECTION = (By.XPATH, ".//div[@class='tab_tab__1SPyG tab_tab_type_current__2BEPc pt-4 pr-10 pb-4 pl-10 noselect']")  # Активный таб


class ProfileLocators:
    # Личный кабинет
    PROFILE_LINK = (By.XPATH, ".//a[text()='Профиль']")  # Ссылка на профиль
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")  # Кнопка "Выход"
    ORDER_HISTORY_LINK = (By.XPATH, ".//a[text()='История заказов']")  # История заказов
    PROFILE_EMAIL = (By.XPATH, ".//label[text()='Email']/following-sibling::input")  # Email в профиле