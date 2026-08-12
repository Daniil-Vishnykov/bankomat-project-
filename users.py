users = [
    {"name": "Daniil", "balance": 10000},
    {"name": "Ivan", "balance": 4500},
    {"name": "Peter", "balance": 1500},
]

def find_user(users, name):
    for user in users:
        if user["name"] == name:
            return user
    return None