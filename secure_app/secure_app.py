import subprocess
import sqlite3
import os
import json

# Секреты больше не хранятся в коде — используем переменные окружения
SECRET_KEY = os.getenv("SECRET_KEY", "default_dev_key")
API_TOKEN = os.getenv("API_TOKEN")

def safe_command_execution():
    """Безопасное выполнение команды ОС (без shell=True и с валидацией)"""
    user_input = input("Введите IP-адрес: ")
    # Простейшая валидация: разрешены только цифры, точки и буквы
    if not all(c.isdigit() or c == '.' or c.isalpha() for c in user_input):
        print("Некорректный IP-адрес")
        return
    # Используем список аргументов, shell=False (по умолчанию)
    subprocess.call(["ping", user_input])

def safe_deserialization():
    """Безопасная десериализация с использованием JSON вместо pickle"""
    data = input("Введите данные в формате JSON: ")
    try:
        obj = json.loads(data)
        print(obj)
    except json.JSONDecodeError:
        print("Некорректный JSON")

def safe_sql_query():
    """Параметризованный SQL-запрос (защита от инъекций)"""
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (name TEXT, pass TEXT)")
    username = input("Введите имя пользователя: ")
    # Используем параметризацию
    cursor.execute("SELECT * FROM users WHERE name = ?", (username,))
    conn.close()

def secure_credentials():
    """Пароль берётся из переменной окружения, а не из кода"""
    correct_password = os.getenv("PASSWORD")
    if correct_password is None:
        print("Пароль не настроен в окружении")
        return
    if input("Введите пароль: ") == correct_password:
        print("Доступ разрешён")

if __name__ == "__main__":
    # Раскомментируйте для теста:
    # safe_command_execution()
    # safe_deserialization()
    # safe_sql_query()
    # secure_credentials()
    pass