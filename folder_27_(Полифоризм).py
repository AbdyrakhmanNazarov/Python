# Урок № 27 (30.08.2025)
# Новая тема Полифоризм ЮАЙДИ

# Транспорт

# Классы: Car, Bike, Bus.
# У каждого есть метод move().
# Car → "Едет по дороге"
# Bike → "Едет по велодорожке"
# Bus → "Везёт пассажиров"

# Сделайте список транспорта и вызовите у всех .move().

# ===============================================================================================
# Пример № 2
# Платёжные системы

# Классы: PayPal, CreditCard, Bitcoin.
# У всех есть метод pay(amount).
# PayPal → выводит "Оплачено через PayPal"
# CreditCard → "Оплачено с карты"
# Bitcoin → "Оплачено биткоинами"

# Пользователь выбирает способ оплаты и программа вызывает .pay().

# class Paypal:
#     def pay(self, amount):
#         self.amount = amount
#         return f"{self.amount} Оплачено через PayPal... "

# class CreditCard:
#     def pay(self, amount):
#         self.amount = amount
#         return f"{self.amount} Оплачено с карты... "
  
# class Bitcoin:
#     def pay(self, amount):
#         self.amount = amount
#         return f"{self.amount} Оплачено биткоинами... "
    
# first = Paypal()
# second = CreditCard()
# third = Bitcoin()

# choose = int(input("""
# Выберите оплату:
# 1) Paypal
# 2) CreditCard
# 3) Bitcoin
#     """))

# if choose == 1:
#     print(first.pay(100))

# elif choose == 2:  
#     print(second.pay(200))

# elif choose == 3:  
#     print(third.pay(300))  

# else:
#     print("Нет других методо, повтоите снова... ")         

# -----------------------------------------------------------------------    

# Пример № 3
# import uuid

# users = ["Hoji", "Tillo", "Bilol"]
# new_users = []

# for element in users:    
#     new_dict = {}
#     new_dict["name"] = element
#     random_id = uuid.uuid4()
#     new_dict["id"] = str(random_id)

#     new_users.append(new_dict)

# for element in new_users:
#     print(element)

# -----------------------------------------------------------------------    

# Пример № 4
# Задание: Система регистрации и входа пользователей с UUID

# Требования:
# Каждый новый пользователь при регистрации получает уникальный ID через uuid.uuid4().

# Пользователь хранится в словаре в виде:
# Python

# {
#     "id": uuid4,
#     "name": str,
#     "email": str,
#     "password": str
# }

# Нужно сделать меню:
# 1 – Регистрация нового пользователя
# 2 – Вход (логин) по email и паролю
# 3 – Список всех пользователей (только ID и имя)
# 4 – Выход из программы

# Условия:
# При входе программа должна проверять, что email существует, а пароль совпадает.
# Если пароль неправильный → вывести "Неверный пароль".
# Если email не найден → вывести "Пользователь не найден".

# ID должен храниться как str(uuid).
# import uuid
# users = [
#     {
#         "id": str(uuid.uuid4()),
#         "name": "Abu",
#         "email": "nazarov13@mail.ru",
#         "password": "3383" 
#     }
# ]

# while True:
#     action = int(input("""
# Выберите действия:
# 1 – Регистрация нового пользователя
# 2 – Вход (логин) по email и паролю
# 3 – Список всех пользователей (только ID и имя)
# 4 – Выход из программы
#                      """))
    
#     # --------------------------------------------------------------------------
#     if action == 1:  
#         print("Вы в разделе 1: Регистрация нового пользователя... ")     
#         creat_name = input("Укажите имя... ")
#         creat_mail = input("Укажите майл... ")
#         creat_password = str(input("Укажите пароль... "))

#         new_acc = {}
#         random_id = uuid.uuid4()
#         new_acc["id"] = str(random_id)
#         new_acc["name"] = creat_name
#         new_acc["email"] = creat_mail
#         new_acc["password"] = creat_password

#         users.append(new_acc)

#         print(f"Вы успешно добавили пользователя... ")

#     # --------------------------------------------------------------------------
#     elif action == 2:
#         print("Вы в разделе 2: Вход (логин) по email и паролю... ") 
#         go_mail = input("Введите майл... ")
#         go_pass = input("Введите пароль... ")

#         for user in users:
#             if go_mail == user["email"] and go_pass == user["password"]:
#                     print("Вы успешно ввошли... ")
                

#     # --------------------------------------------------------------------------
#     elif action == 3:
#         for user in users:
#             print(f"{user["name"]} - {user["id"]}")

#     # --------------------------------------------------------------------------
#     elif action == 4:
#         print("Вы вышли из программы... ")
#         break

#     # --------------------------------------------------------------------------
#     else:
#         print("Повторите снова... ")