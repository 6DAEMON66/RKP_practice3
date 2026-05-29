import subprocess 

import pickle 

import sqlite3 

 

SECRET_KEY = "admin:supersecret123" 

API_TOKEN = "ghp_a1b2c3d4e5f6g7h8i9j0k" 

 

def unsafe_command_execution(): 

    """Уязвимость: внедрение команд ОС""" 

    user_input = input("Введите IP-адрес: ") 

    # Прямая подстановка пользовательского ввода в команду 

    subprocess.call("ping " + user_input, shell=True) 

 

def unsafe_deserialization(): 

    """Уязвимость: небезопасная десериализация""" 

    data = input("Введите сериализованные данные: ") 

    # pickle.load может выполнить произвольный код 

    obj = pickle.loads(data.encode()) 

    print(obj) 

 

def sql_injection(): 

    """Уязвимость: SQL-инъекция""" 

    conn = sqlite3.connect(':memory:') 

    cursor = conn.cursor() 

    cursor.execute("CREATE TABLE users (name TEXT, pass TEXT)") 

    username = input("Введите имя пользователя: ") 

    # Конкатенация строк вместо параметризованного запроса 

    cursor.execute(f"SELECT * FROM users WHERE name = '{username}'") 

 

def hardcoded_credentials(): 

    """Уязвимость: жёстко заданные учётные данные""" 

    password = "qwerty123" 

    if input("Введите пароль: ") == password: 

        print("Доступ разрешён")