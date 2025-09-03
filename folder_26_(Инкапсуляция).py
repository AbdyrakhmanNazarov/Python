# Урок № 26 (28.08.2025)
# hasattr()
# getattr()
# isimstance()
# Не только атрибуты но и методы тоже манипулировать


# Новая тема Инкапсуляция

# Пример № 1
# Пользователь и пароль

# Класс User:
# атрибуты: name, __password
# метод login(password) возвращает True/False
# метод change_password(old, new) меняет пароль только если старый правильный

# class User:
#     def __init__(self, name, password):
#         self.name = name
#         self.__password = password

#     def login(self, password):
#         if self.__password == password:
#             return f"Правильно... "

#         else:
#             return f"Не правильно... "

#     def change_password(self, old, new):
#         if self.__password == old:
#             self.__password = new
#             return f"Ваш пароль успешно обновлен... "

#         else:
#             return f"Вы ввели старый пароль не правильно, попробуйте сново... "

# user = User("Abu", 3383)
# #----------------------------

# chek = user.login(338)
# print(chek) # Проверка пароля верный/неверный
# #----------------------------

# change = user.change_password(338, 1313)
# print(change) # Смена пароля

# -------------------------------------------------------------------------------------

# Пример № 2
# Банк и несколько счетов

# Класс BankAccount:
# приватные поля: __owner, __balance
# метод deposit(amount)
# метод withdraw(amount)
# метод get_balance()

# Класс Bank:
# приватный список __accounts
# метод create_account(owner, start_balance)
# метод transfer(from_owner, to_owner, amount) переводит деньги между счетами

# Задача: создать банк, открыть 3 счёта, сделать несколько переводов и показать баланс всех клиентов.

# class BankAccount:
#     def __init__(self, owner, balance):
#         self.__owner = owner
#         self.__balance = balance

#     #----------------------------
#     def deposit(self, amount):       
#         self.__balance += amount
#         return f"""
# Вы успешно пополнили на счет: {amount} сом,
# ваш текущий счет: {self.__balance} сом... """  

#     #----------------------------            
#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#             return f"""
# Вы успешно вывели из счета: {amount} сом,
# ваш текущий счет: {self.__balance} сом... """
        
#         else:
#             return f"""
# Недостаточно средств на счете!
# Ваш баланс: {self.__balance} сом... """
        
#     #----------------------------
#     def get_balance(self):
#         return f"Ваш текущий счет: {self.__balance} сом... "
    
#     def get_balance_value(self):   
#         return self.__balance
    
#     def get_owner(self):
#         return self.__owner
    
#     def __str__(self):
#         return f"{self.__owner}: {self.__balance} сом"
#     #----------------------------



# class Bank:
#     def __init__(self, accounts: list = []):
#         # if accounts is None:  
#         #     accounts = []
#         self._accounts = accounts

#     def create_account(self, owner, start_balance):
#         for acc in self._accounts:
#             if acc.get_owner() == owner:
#                 print(f"Счёт для {owner} уже существует... ")
#                 return acc
        
#         account = BankAccount(owner, start_balance)
#         self._accounts.append(account)
#         return account    

#     #----------------------------
#     def find_account(self, owner):
#         for acc in self._accounts:
#             if acc.get_owner() == owner:
#                 return acc
#         return None

#     #----------------------------
#     def transfer(self, from_owner, to_owner, amount):
#         from_acc = self.find_account(from_owner)
#         to_acc = self.find_account(to_owner)

#         if not from_acc or not to_acc:
#             return "Один из счетов не найден... "
        
#         if from_acc.get_balance_value() < amount:   
#             return f"Недостаточно средств у {from_owner}... "

#         from_acc.withdraw(amount)
#         to_acc.deposit(amount)
#         return f" Перевод {amount} сом: {from_owner} → {to_owner}... "

#     #----------------------------
#     def show_all_accounts(self):
#         print("\nБалансы клиентов:")
#         for acc in self._accounts:
#             print(acc)


# # ---------------- ТЕСТ ----------------
# bank = Bank()

# acc1 = bank.create_account("Abu", 1000)
# acc2 = bank.create_account("Ali", 1500)
# acc3 = bank.create_account("Aza", 500)

# # Переводы
# print(bank.transfer("Abu", "Ali", 300))
# print(bank.transfer("Ali", "Aza", 200))
# print(bank.transfer("Aza", "Abu", 100))

# # Показать всех
# bank.show_all_accounts()

# ====================================================================================================
# Дом работа
# 1. Онлайн-игроки

# Класс Player:
# приватные поля: __nickname, __hp, __level
# метод damage(amount) уменьшает hp (минимум 0)
# метод heal(amount) восстанавливает hp (макс. 100)
# метод level_up() повышает уровень игрока
# метод get_status() показывает имя, уровень и здоровье

# Задача: создать бой между двумя игроками, где они наносят урон друг другу.
# import random

# class Player:
#     def __init__(self, nickname, hp, level):
#         self.__nickname = nickname
#         self.__hp = hp
#         self.__level = level
#     # ------------------------------------------------

#     def damage(self, amount):
#         if self.__hp > 0:
#             self.__hp -= amount
#             if self.__hp < 0:
#                 self.__hp = 0
#             return f"{self.__nickname} получил урон {amount}%, остаток здоровья {self.__hp}%..."
#         else:
#             return f"{self.__nickname} уже проиграл, здоровье {self.__hp}%..."
#     # ------------------------------------------------

#     def heal(self, amount):
#         if self.__hp > 0:
#             self.__hp += amount
#             if self.__hp > 100:
#                 self.__hp = 100
#             return f"{self.__nickname} восстановил здоровье на {amount}%, текущее здоровье {self.__hp}%..."
#         else:
#             return f"{self.__nickname} не может лечиться — здоровье {self.__hp}%..."
#     # ------------------------------------------------

#     def level_up(self):
#         self.__level += 1
#         return f"{self.__nickname} повысил уровень! Теперь уровень {self.__level}."
#     # ------------------------------------------------

#     def get_status(self):
#         return f"{self.__nickname} — уровень: {self.__level}, здоровье: {self.__hp}%"
#     # ------------------------------------------------

#     def is_alive(self):
#         return self.__hp > 0
#     # ------------------------------------------------


# def battle(player1, player2):
#     print("Битва... ")
#     round_num = 1

#     while player1.is_alive() and player2.is_alive():
#         print(f"\nРаунд {round_num}:")
       
#         damage1 = random.randint(1, 10)
#         print(player2.damage(damage1))

#         if player2.is_alive():
#             damage2 = random.randint(1, 10)
#             print(player1.damage(damage2))

#         round_num += 1

#     if player1.is_alive():
#         print(f"\n Победил {player1.get_status()}")
#         print(player1.level_up())
#     else:
#         print(f"\n Победил {player2.get_status()}")
#         print(player2.level_up())

# first = Player("First", 50, 1)
# second = Player("Second", 50, 1)

# battle(first, second)

# -----------------------------------------------------------------------------------------------------
# 2. Система бронирования авиабилетов

# Класс Flight:

# приватные поля:
# __flight_number (номер рейса)
# __seats_total (всего мест)
# __seats_taken (занятые места)

# методы:
# book_seat() — бронирует место (если свободно)
# cancel_booking() — отменяет бронь
# get_available_seats() — возвращает количество свободных мест
# get_info() — показывает номер рейса и сколько мест осталось

# Задача:
# Создать рейс с 5 местами.
# Забронировать 3 места.
# Попробовать забронировать больше мест, чем доступно (должно вывести сообщение «нет мест»).
# Отменить бронь и проверить, что места снова доступны.

# class Flight:
#     def __init__(self, flight_number, seats_total, seats_taken):
#         self.__flight_number = flight_number
#         self.__seats_total = seats_total
#         self.__seats_taken = seats_taken


#     # ------------------------------------------------
#     def book_seat(self, book):
#         self.book = book

#         if self.__seats_total - self.__seats_taken >= self.book:
#             self.__seats_taken += self.book
#             if self.__seats_total - self.__seats_taken == 0:
#                 return f"""
# Вы успешно забронировали {self.book} мест,
# на рейс № {self.__flight_number} доступных мест больше нет... """
#             else:
#                 return f"""
# Вы успешно забронировали {self.book} мест,
# на рейс № {self.__flight_number} доступно еще {self.__seats_total - self.__seats_taken} мест... """

#         else:
#             return f"""
# Вы не можете забронировать на {self.book} мест,
# в рейсе № {self.__flight_number} остается свободных {self.__seats_total - self.__seats_taken} мест..."""


#     # ------------------------------------------------
#     def cancel_booking(self, book_cancel):
#         self.book_cancel = book_cancel

#         if self.book >= self.book_cancel:
#             self.__seats_taken -= self.book_cancel
#             return f"""
# Вы успешно отметили бронь на {self.book_cancel} мест,
# на рейс № {self.__flight_number} доступно еще {self.__seats_taken} мест... """

#         else:
#             return f"""
# Вы не можете отменить бронь на {self.book_cancel} мест,
# это больше чем вы забронировали ранее на {self.book} мест,
# попробуйте еще раз..."""


#     # ------------------------------------------------
#     def get_available_seats(self):
#         if self.__seats_total - self.__seats_taken > 0:
#             return f"""
# Свободных {self.__seats_taken} мест... """

#         else:
#             return f"""
# К сожалению нету свободных мест... """


#     # ------------------------------------------------
#     def get_info(self):
#         if self.__seats_total - self.__seats_taken > 0:
#             return f"""
# На рейс № {self.__flight_number} есть еще {self.__seats_taken} свободных мест... """

#         else:
#             return f"""
# На рейс № {self.__flight_number} к сожалению нету свободных мест... """


# flight = Flight(777, 5, 0) # Создать рейс с 5 местами
# # ------------------------------------------------

# book = flight.book_seat(5)
# print(book) # Бронь
# # ------------------------------------------------

# book_cancel = flight.cancel_booking(6)
# print(book_cancel) # Отмена брони
# # ------------------------------------------------

# get_free_book = flight.get_available_seats()
# print(get_free_book) # Информация о свободных мест на рейс
# # ------------------------------------------------

# get_inf = flight.get_info()
# print(get_inf) # Информация о рейсе
# # ------------------------------------------------



# ------------------------------------------------
# class Player:
#     def __init__(self, name, hp):
#         self.name = name
#         self.hp = hp

#     def is_alive(self):
#         return self.hp > 0   # жив, если здоровье больше 0

#     def damage(self, amount):
#         self.hp = max(self.hp - amount, 0)  # уменьшаем здоровье, минимум 0

# player1 = Player("Ali", 50)
# player2 = Player("Beka", 40)

# while player1.is_alive() and player2.is_alive():
#     player1.damage(10)   # Али получает урон
#     player2.damage(15)   # Бека получает урон
#     print(f"{player1.name}: {player1.hp} HP | {player2.name}: {player2.hp} HP")

# print("Бой закончен!")
# # ------------------------------------------------