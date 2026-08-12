from users import users, find_user
from bank_operation import deposit_to_user, withdraw_from_user, transfer, show_balance

while True:
    print("=== Банкомат ===")
    print("1. Пополнить баланс")
    print("2. Снять деньги")
    print("3. Перевести деньги")
    print("4. Посмотреть баланс")
    print("5. Выход")
    choice = input("Введите номер операции: ")

    if choice == "1":
        name = input("Введите имя пользователя: ")
        try:
            amount = int(input("Введите сумму для пополнения: "))
        except ValueError:
            print("Некорректная сумма")
            continue
        deposit_to_user(users, name, amount)
    
    elif choice == "2":
        name = input("Введите имя пользователя: ")
        try:
            amount = int(input("Введите сумму для снятия: "))
        except ValueError:
            print("Некорректная сумма")
            continue
        withdraw_from_user(users, name, amount)
    
    elif choice == "3":
        sender_name = input("Введите имя отправителя: ")
        receiver_name = input("Введите имя получателя: ")
        try:
            amount = int(input("Введите сумму для перевода: "))
        except ValueError:
            print("Некорректная сумма")
            continue
        transfer(users, sender_name, receiver_name, amount)
    
    elif choice == "4":
        name = input("Введите имя пользователя:")
        show_balance(users, name)

    elif choice == "5":
        print("Выход из программы")
        break
