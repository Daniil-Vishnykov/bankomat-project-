from bank_operation import deposit_to_user, withdraw_from_user, transfer
from users import find_user

users =[{"name": "Test", "balance": 1000}
        ]
deposit_to_user(users, "Test", -500)
assert users[0]["balance"] == 1000
result = deposit_to_user(users, "Vasya", 500)
assert result == "Пользователь не найден "

def test_withdraw_success():
    users = [
        {"name": "Daniil", "balance": 10000},
    ]

    result = withdraw_from_user(users, "Daniil", 3000)

    assert result["name"] == "Daniil"
    assert result["balance"] == 7000

def test_withdraw_not_enough_money():
    users = [
        {"name": "Daniil", "balance": 1000},
    ]

    result = withdraw_from_user(users, "Daniil", 2000)

    assert result == "Недостаточно средств"
    assert users[0]["balance"] == 1000
def test_withdraw_negative_amount():
    users = [
        {"name": "Daniil", "balance": 1000},
    ]

    result = withdraw_from_user(users, "Daniil", -500)

    assert result == "Некорректная сумма для снятия"
    assert users[0]["balance"] == 1000

def test_transfer_success():
    users = [
        {"name": "Daniil", "balance": 10000},
        {"name": "Ivan", "balance": 5000},
    ]

    result = transfer(users, "Daniil", "Ivan", 3000)

    daniil = find_user(users, "Daniil")
    ivan = find_user(users, "Ivan")

    assert daniil["balance"] == 7000
    assert ivan["balance"] == 8000

def test_transfer_sender_not_found():
    users = [
        {"name": "Daniil", "balance": 10000},
        {"name": "Ivan", "balance": 5000},
    ]

    result = transfer(users, "Vasya", "Ivan", 3000)
    assert result == "Отправитель не найден"
    assert users[0]["balance"] == 10000
    assert users[1]["balance"] == 5000

def test_transfer_receiver_not_found():
    users = [
        {"name": "Daniil", "balance": 10000},
        {"name": "Ivan", "balance": 5000},
    ]

    result = transfer(users, "Daniil", "Vasya", 3000)

    assert result == "Получатель не найден"
    assert users[0]["balance"] == 10000
    assert users[1]["balance"] == 5000

def test_transfer_negative_amount():
    users = [
        {"name": "Daniil", "balance": 10000},
        {"name": "Ivan", "balance": 5000},
    ]

    result = transfer(users, "Daniil", "Ivan", -500)

    assert result == "Некорректная сумма для перевода"
    assert users[0]["balance"] == 10000
    assert users[1]["balance"] == 5000

def test_transfer_not_enough_money():
    users = [
        {"name": "Daniil", "balance": 1000},
        {"name": "Ivan", "balance": 5000},
    ]

    result = transfer(users, "Daniil", "Ivan", 3000)

    assert result == "Недостаточно средств у отправителя"
    assert users[0]["balance"] == 1000
    assert users[1]["balance"] == 5000
print("Тест отсутствующего пользователя пройден")
print("Тест не правильной суммы пройден!")