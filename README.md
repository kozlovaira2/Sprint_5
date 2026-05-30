# Sprint_5 - Автотесты для Stellar Burgers

Проверяется функциональность регистрации, входа, личного кабинета и конструктора бургеров для сервиса Stellar Burgers https://stellarburgers.education-services.ru

# Структура проекта  
conftest.py - фикстуры для браузеров  
locators.py - локаторы элементов  
data.py - тестовые данные  
helpers.py - вспомогательные функции (использование зарегистрированного пользователя и генерация email для нового пользователя)  
tests/ - директория с тестами  

# Что проверяется в тестах

### [Регистрация](tests/test_registration.py)  
test_successful_registration - успешная регистрация с валидными данными  
test_registration_invalid_password_error - ошибка при пароле менее 6 символов  

### [Вход](tests/test_login.py)  
test_login_from_main_page - вход через кнопку «Войти в аккаунт»  
test_login_from_personal_account_button - вход через «Личный кабинет»  
test_login_from_registration_page - вход через форму регистрации  
test_login_from_forgot_password_page - вход через форму восстановления пароля  

### [Личный кабинет](tests/test_profile.py)  
test_go_to_personal_account - переход в личный кабинет  
test_go_from_profile_to_constructor_by_button - переход в конструктор по кнопке «Конструктор»  
test_go_from_profile_to_constructor_by_logo - переход в конструктор по логотипу  
test_logout_from_account - выход из аккаунта

### [Конструктор](tests/test_constructor.py)  
test_switch_to_buns_section - переход к разделу «Булки»  
test_switch_to_sauces_section - переход к разделу «Соусы»  
test_switch_to_fillings_section - переход к разделу «Начинки»# Sprint_5
