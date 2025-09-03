# Урок № 25 (26.08.2025) 
# Новая тема Наследование
# Пример № 1
# Сделать базовый класс Person (name, age).
# Создать дочерние классы Student и Teacher с разными методами (study, teach).

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
        
# class Student(Person):  
#     def study(self):
#         print(f"Студент имя {self.name} возраст {self.age} лет, учиться в Универе...")

# class Teacher(Person):    
#     def taech(self):
#         print(f"Учитель имя {self.name} возраст {self.age} лет, преподает к студентам... ")


# result_person = Person("", 0)
# result_student = Student("Abu", 32)  
# result_teacher = Teacher("Hoji", 25)      
# result_student.study()
# result_teacher.taech()
# ==================================================================================================

# Пример № 2
# Сделать базовый класс Shape (фигура).
# От него унаследовать Rectangle и Circle, добавить методы для подсчёта площади.

# class Shape:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b

# class Rectangle(Shape):    
#     def result_s1(self):
#         s = self.a * self.b
#         print(f"Площадь прямоугольника равна {s}")

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def result_s2(self):
#         s = 3.14 * (self.radius ** 2)
#         print(f"Площадь круга равна {s}")

# result_shape = Shape("", 0)
# result_rectangle = Rectangle(5, 4)
# result_circle = Circle(5)

# result_rectangle.result_s1()
# result_circle.result_s2()
# ==================================================================================================

# Пример № 3
# Сделать класс Employee (имя, зарплата).
# От него унаследовать Manager, добавить метод add_bonus().

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

# class Manager(Employee):    
#     def add_bonuce(self, bonus):        
#         print(f"Я менеджер у меня зарпалата {self.salary} + бонус {bonus} итого {self.salary + bonus}")

# result = Employee("", 0)
# result_manager = Manager("Ali", 1000)
# result_manager.add_bonuce(500)
# ==================================================================================================
# Пример № 4
# Библиотека

# Сделай базовый класс Book (title, author, year).
# От него унаследуй:
# EBook (добавь file_size и метод download)
# AudioBook (добавь duration и метод play)

# Создай список разных книг и пройди по нему циклом, вызывая их методы.
# books_list = []

# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year
#         books_list.append(self)

#     def __str__(self):
#         return f"{self.title} — {self.author}, {self.year}"    

# class EBook(Book):
#     def __init__(self, title, author, year, file_size):
#         super().__init__(title, author, year)
#         self.file_size = file_size

#     def download(self):
#         print(f"Вы скачали книгу под названием {self.title}, автор: {self.author}, год: {self.year}, размер: {self.file_size} megabait... ")

#     def __str__(self):
#         return f"{self.title} — {self.author}, {self.year}, файл {self.file_size} MB"  
    
# class AudioBook(Book):
#     def __init__(self, title, author, year, duration):
#         super().__init__(title, author, year)
#         self.duration = duration

#     def play(self):
#         print(f"Вы начали слушать книгу под названием {self.title}, автор: {self.author}, год: {self.year}, длительность: {self.duration} минут... ")

#     def __str__(self):
#         return f"{self.title} — {self.author}, {self.year}, длительность {self.duration} мин"  

# result_book = Book("Белый пароход", "Ч. Айтматов", 1970)
# result_ebook = EBook("Джамиля", "Ч. Айтматов", 1958, 758)   
# result_audioBook = AudioBook("И дольше века длиться день", "Ч. Айтматов", 1980, 138)
# # result_ebook.download()
# # result_audioBook.play()

# for book in books_list:
#     print(book)
    
# print()

# for element in books_list:
#     if isinstance(element, EBook):
#         element.download()
        
#     elif isinstance(element, AudioBook):
#         element.play()         
    
# ==================================================================================================

# ----------------------------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------------------------------
# Дом работа
# 1 .Интернет-магазин

# Базовый класс: Product (name, price, quantity).
# Дочерние:
# FoodProduct (дата истечения срока годности, метод is_expired())
# ElectronicProduct (гарантия в годах, метод check_warranty(years_used)).

# Создай список товаров разных типов, фильтруй по условиям (только не просроченные, только с гарантией).
# import datetime
# today = datetime.date.today()

# shop = []

# class Product:
#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity             
#         shop.append(self)

#     def __str__(self):
#         return f"{self.name}"    

# class FoodProduct(Product):
#     def __init__(self, name, price, quantity, expiration_date):
#         super().__init__(name, price, quantity)
#         self.expiration_date = expiration_date

#     def is_expired(self):
#         return self.expiration_date < today
#         # print(f"Продукт: {self.name}, цена: {self.price} $, кол-во: {self.quantity} шт, срок годности: до {self.expiration_date} г.")

#     def __str__(self):        
#         return f"{self.name} - {self.expiration_date} г."

# class ElectronicProduct(Product):
#     def __init__(self, name, price, quantity, years_used):
#         super().__init__(name, price, quantity)
#         self.years_used = years_used 

#     def check_warranty(self):
#         return self.years_used < today.year
#         # print(f"Товар: {self.name}, цена: {self.price} $, кол-во: {self.quantity} шт, гарантия до {self.years_used} г.")

#     def __str__(self):        
#         return f"{self.name} - {self.years_used} г."
     
# Product("Стол", 100, 5)     
# FoodProduct("Агуша", 0.25, 1000, expiration_date = datetime.date(2025, 12, 28))
# FoodProduct("Хлеб", 1.2, 50, expiration_date = datetime.date(2023, 8, 28))  # просроченный
# ElectronicProduct("Утюг", 250, 15, years_used = today.year + 2)
# ElectronicProduct("Телевизор", 500, 3, years_used = today.year - 1)  # гарантия вышла
# print()

# for elements in shop:
#     if isinstance(elements, FoodProduct) and not elements.is_expired():
#         print(elements)

# for elements in shop:
#     if isinstance(elements, ElectronicProduct) and not elements.check_warranty():
#         print(elements)
    
# ==================================================================================================

# 2. Игра с героями

# Базовый класс: Character (name, hp, attack).
# Дочерние:
# Warrior (сильная атака, но меньше hp)
# Mage (меньше атаки, но есть метод cast_spell(damage)).

# Пусть два героя сражаются друг с другом в цикле до победы.
# life = int(input("Укажите здоровье героев например 100%... "))

# import random

# # ---------------- Базовый класс ----------------
# class Character:
#     def __init__(self, name, hp, attack):
#         self.name = name
#         self.hp = hp
#         self.attack = attack

#     def is_alive(self):
#         return self.hp > 0

#     def take_damage(self, damage):
#         self.hp -= damage
#         if self.hp < 0:
#             self.hp = 0
#         return f"{self.name} получил урон {damage}, здоровье осталось {self.hp}."

#     def get_status(self):
#         return f"{self.name} — HP: {self.hp}, Атака: {self.attack}"


# # ---------------- Воин ----------------
# class Warrior(Character):
#     def attack_enemy(self, enemy):
#         # У воина сильная атака, но меньше HP
#         damage = self.attack + random.randint(2, 5)
#         return enemy.take_damage(damage)


# # ---------------- Маг ----------------
# class Mage(Character):
#     def attack_enemy(self, enemy):
#         # Меньше атаки, но шанс заклинания
#         if random.random() < 0.3:  # 30% шанс кастовать заклинание
#             return self.cast_spell(enemy)
#         else:
#             damage = self.attack + random.randint(0, 2)
#             return enemy.take_damage(damage)

#     def cast_spell(self, enemy):
#         damage = self.attack * 2 + random.randint(1, 5)
#         return f"{enemy.take_damage(damage)} (заклинание!)"


# # ---------------- Бой ----------------
# def battle(hero1, hero2):
#     print("⚔️ Битва началась!")
#     round_num = 1

#     while hero1.is_alive() and hero2.is_alive():
#         print(f"\nРаунд {round_num}:")
#         print(hero1.attack_enemy(hero2))
#         if hero2.is_alive():
#             print(hero2.attack_enemy(hero1))
#         round_num += 1

#     # Победитель
#     if hero1.is_alive():
#         print(f"\n🏆 Победил {hero1.name}!")
#     else:
#         print(f"\n🏆 Победил {hero2.name}!")


# # ---------------- Тест ----------------
# life = int(input("Укажите здоровье героев например 100... "))

# warrior = Warrior("Воин", life // 2, 10)  # сильнее атакует, но меньше HP
# mage = Mage("Маг", life, 5)              # больше HP, но слабее атака

# print(warrior.get_status())
# print(mage.get_status())

# battle(warrior, mage)

# ==================================================================================================

# 3. Такси-сервис

# Базовый класс: Car (brand, model, year, price_per_km).
# Дочерние:
# TaxiCar (считает стоимость поездки по километрам)
# LuxuryCar (считает стоимость поездки дороже, +20% от цены)

# Сделай список машин, посчитай поездку на каждой.
# km = int(input("Укажите километр... "))
# table_chek = []

# class Car:
#     def __init__(self, brand, model, year, price_per_km):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.price_per_km = price_per_km
#         table_chek.append(self)

#     def __str__(self):
#         return f"{self.brand} - {self.model}: "
# #--------------------------------------------------------------------------------------------------------------------------------------------------------------
# class TaxiCar(Car):
#     def __init__(self, brand, model, year, price_per_km, km):
#         super().__init__(brand, model, year, price_per_km)
#         self.km = km

#     def result_total(self):
#         self.price_taxi_car = self.price_per_km * self.km 
#         print(f"""
# Поездка на автомобиле Марки {self.brand}, модель {self.model}, год выпуска {self.year}, по цене за 1 км {self.price_per_km} сом...            
# составляет цену на TaxiCar за {self.km} километров, составило: {self.price_taxi_car} сом... """)        

#     def __str__(self):
#         return f"{self.brand} - {self.model}: {self.price_taxi_car} сом..."   
    

# class LuxuryCar(Car):
#     def __init__(self, brand, model, year, price_per_km, km):
#         super().__init__(brand, model, year, price_per_km)
#         self.km = km

#     def result_total(self):
#         self.price_taxi_car = (self.price_per_km + (self.price_per_km * 20 / 100 )) * self.km 
#         print(f"""
# Поездка на автомобиле Марки {self.brand}, модель {self.model}, год выпуска {self.year}, по цене за 1 км {self.price_per_km} сом + 20% это: {self.price_per_km * 20 / 100} сом...            
# составляет цену на LuxuryCar за {self.km} километров, составило: {self.price_taxi_car} сом... """)
        
#     def __str__(self):
#         return f"{self.brand} - {self.model}: {self.price_taxi_car} сом..."   
# #--------------------------------------------------------------------------------------------------------------------------------------------------------------
# result = Car("", "", 0, 0)    
# result_taxicar = TaxiCar("Kia", "Rio", 2020, 150, km)
# result_luxurycar = LuxuryCar("Toyota", "Camry", 2024, 150, km)

# result_taxicar.result_total()  
# result_luxurycar.result_total() 
# print()

# for element in table_chek:
#     print(element) 
# ==================================================================================================