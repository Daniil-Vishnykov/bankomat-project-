from users import find_user

def deposit_to_user(users, name, amount): # Функция для пополнения баланса пользователя
    user = find_user(users, name) # Находим пользователя по имени
    if user is None:
        return "Пользователь не найден "
    if amount <= 0: # следим, что сумма пополнения больше 0
        return"Некорректная сумма для пополнения"
        
    user["balance"] += amount
    return user

def withdraw_from_user(users, name, amount): # Функция для снятия денег с баланса пользователя
    user = find_user(users, name) # Находим пользователя по имени
    if user is None:
        return"Пользователь не найден"
        
    if amount <= 0: # следим, что сумма снятия больше 0
        return"Некорректная сумма для снятия"
        
    if amount > user["balance"]: # проверяем, что сумма снятия не превышает баланс пользователя
        return"Недостаточно средств"
        
    user["balance"] -= amount
    return user

def transfer(users, sender_name, receiver_name, amount): # Функция для перевода денег от одного пользователя другому
    sender = find_user(users, sender_name) # Находим отправителя по имени
    receiver = find_user(users, receiver_name) # Находим получателя по имени
    if sender is None:
        return"Отправитель не найден"
        
    if receiver is None:
        return"Получатель не найден"
        
    if amount <= 0: # следим, что сумма перевода больше 0
        return"Некорректная сумма для перевода"
        
    if amount > sender["balance"]: # проверяем, что сумма перевода не превышает баланс отправителя
        return"Недостаточно средств у отправителя"
        
    sender["balance"] -= amount # Снимаем деньги с баланса отправителя
    receiver["balance"] += amount # Добавляем деньги на баланс получателя
    return {"sender": sender,
            "receiver": receiver}
def show_balance(users, name):
    user = find_user(users, name)

    if user is None:
        print("Пользователь не найден")
        return
    print(f"Баланс пользователя {name}:{user['balance']}")