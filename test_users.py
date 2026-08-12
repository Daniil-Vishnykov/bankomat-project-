# Импортируем функцию find_user из файла users.py
# Она нужна для поиска пользователя по имени
from users import find_user

# Импортируем функцию пополнения баланса
from bank_operation import deposit_to_user

# Импортируем функцию снятия денег
from bank_operation import withdraw_from_user

# Импортируем функцию перевода денег
from bank_operation import transfer


# Создаём тест, который проверяет поиск существующего пользователя
def test_find_user():

    # Создаём список пользователей для нашего теста
    users = [
        # Первый пользователь
        {"name": "Daniil", "balance": 10000},

        # Второй пользователь
        {"name": "Ivan", "balance": 4500},
    ]

    # Ищем пользователя с именем Daniil
    user = find_user(users, "Daniil")

    # Проверяем, что найден пользователь именно Daniil
    assert user["name"] == "Daniil"


# Создаём тест, который проверяет поиск НЕсуществующего пользователя
def test_find_user_not_found():

    # Создаём список пользователей
    users = [
        # Первый пользователь
        {"name": "Daniil", "balance": 10000},

        # Второй пользователь
        {"name": "Ivan", "balance": 4500},
    ]

    # Пытаемся найти пользователя Alex
    # Такого пользователя в списке нет
    user = find_user(users, "Alex")

    # Проверяем, что функция вернула None
    assert user is None


# Создаём тест пополнения баланса
def test_deposit():

    # Создаём пользователя с балансом 10000
    users = [
        {"name": "Daniil", "balance": 10000},
    ]

    # Пополняем баланс Daniil на 500
    # Результат функции сохраняем в переменную result
    result = deposit_to_user(users, "Daniil", 500)

    # Проверяем, что функция вернула пользователя Daniil
    assert result["name"] == "Daniil"

    # Проверяем, что баланс увеличился с 10000 до 10500
    assert result["balance"] == 10500


# Создаём тест снятия денег
def test_withdraw():

    # Создаём пользователя с балансом 10000
    users = [
        {"name": "Daniil", "balance": 10000},
    ]

    # Снимаем с его баланса 1000
    withdraw_from_user(users, "Daniil", 1000)

    # Снова находим пользователя после операции
    user = find_user(users, "Daniil")

    # Проверяем, что баланс стал 9000
    assert user["balance"] == 9000


# Создаём тест перевода денег между двумя пользователями
def test_transfer():

    # Создаём двух пользователей
    users = [
        # У Daniil 10000
        {"name": "Daniil", "balance": 10000},

        # У Ivan 4500
        {"name": "Ivan", "balance": 4500},
    ]

    # Переводим 1000 от Daniil к Ivan
    transfer(users, "Daniil", "Ivan", 1000)

    # Находим Daniil после перевода
    daniil = find_user(users, "Daniil")

    # Находим Ivan после перевода
    ivan = find_user(users, "Ivan")

    # Проверяем, что у Daniil стало 9000
    assert daniil["balance"] == 9000

    # Проверяем, что у Ivan стало 5500
    assert ivan["balance"] == 5500


# Создаём тест ситуации,
# когда пользователь пытается снять больше денег, чем у него есть
def test_withdraw_not_enough_money():

    # Создаём пользователя с балансом 1000
    users = [
        {"name": "Daniil", "balance": 1000},
    ]

    # Пытаемся снять 5000
    # Денег недостаточно
    withdraw_from_user(users, "Daniil", 5000)

    # Находим пользователя после неудачной операции
    user = find_user(users, "Daniil")

    # Проверяем, что баланс НЕ изменился
    # Он должен остаться 1000
    assert user["balance"] == 1000


# Создаём тест отрицательной суммы при снятии
def test_withdraw_negative_amount():

    # Создаём пользователя с балансом 1000
    users = [
        {"name": "Daniil", "balance": 1000},
    ]

    # Пытаемся снять отрицательную сумму
    # Например, -500
    withdraw_from_user(users, "Daniil", -500)

    # Находим пользователя после операции
    user = find_user(users, "Daniil")

    # Проверяем, что баланс не изменился
    assert user["balance"] == 1000

def test_deposit_success():
    users = [
        {"name": "Daniil", "balance": 10000},
    ]

    result = deposit_to_user(users, "Daniil", 500)

    assert result["name"] == "Daniil"
    assert result["balance"] == 10500