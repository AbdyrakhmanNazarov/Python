# Урок № 24 (23.08.2025)
# ООП
# Работа в классе...
# 1. Создать класс User с атрибутами: name, email.
# Сделать метод say_hello(), который выводит: "Привет, я {name}".

# class User:
#     def __init__(self, name, email):
#         self.name = name
#         self.email = email

#     def say_hello(self):
#         print(f"Привет, я {self.name}")    

# user1 = User("Abu", "nazarov13@mail.ru")  
# user1.say_hello() 
# =================================================================================


# 2. Класс Rectangle
# Создай класс Rectangle с атрибутами: width, height.
# Добавь методы:
# area() — возвращает площадь,
# perimeter() — возвращает периметр.
# example_width = int(input("Введите ширину... "))
# example_height = int(input("Введите высоту... "))

# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         print(f"Площадь равна : {self.width * self.height}")    

#     def perimeter(self):
#         print(f"Периметр равен : {2 * (self.width + self.height)}")  

# result = Rectangle(example_width, example_height)  
# result.area() 
# result.perimeter()    
# =================================================================================


# 3. Класс Book
# Создай класс Book с атрибутами: title, author, year.
# Добавь метод get_info(), который выводит строку:
# "Книга: {title}, Автор: {author}, Год: {year}"
# exanple_book = input("Введите название книги... ")
# exanple_author = input("Укажите автора данной книги... ")
# exanple_year = int(input("Укажиет год выпуска книги... "))

# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year

#     def get_info(self):
#         print(f"Книга: {self.title}, Автор: {self.author}, Год: {self.year}") 
    

# result = Book(exanple_book, exanple_author, exanple_year)    
# result.get_info()
# =================================================================================


# 4. Класс Student
# Создай класс Student с атрибутами: name, grade (оценка).
# Добавь метод is_passed(), который проверяет:
# если grade >= 60, вернуть "Сдал",
# иначе "Не сдал".
# example_name = input("Введите имя... ")
# example_grade = int(input("Введите балл... "))

# class Student:
#     def __init__(self, name, grade):
#         self.name = name
#         self.grade = grade

#     def is_passed(self):
#         if self.grade >= 60:
#             print("Сдал... ")

#         else:
#             print("Не сдал... ")    


# result = Student(example_name, example_grade)
# result.is_passed()
# =================================================================================


# 5. 
# example_distance = int(input("Укажите сколько километров проехали... "))

# class Car:
#     def __init__(self, brand, model, price, color, bak, rashod):
#         self.brand = brand
#         self.model = model
#         self.price = price
#         self.color = color
#         self.bak = bak
#         self.rashod = rashod

#     def drive(self):
#         print(f"""
#             Топливо в баке равна {self.bak} литров
#             Расход на 100 км равна : {self.rashod} литров
#             Проехал {example_distance} километров и израходовал {(example_distance * self.rashod) / 100} литров остается в баке {self.bak - ((example_distance * self.rashod) / 100)} литров бензина... """)    
        
# result = Car("BMW", "X5", 40000, "Черный", 80, 20)    
# result.drive()   

# =================================================================================


# ----------------------------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------------------------------
# Дом работа
# 1. Класс ShoppingCart

# Создай класс ShoppingCart, у которого есть:
# атрибут items (словарь {товар: цена});

# методы:
# add_item(product, price) — добавляет товар;
# remove_item(product) — удаляет товар;
# total() — возвращает общую сумму;
# show_items() — показывает список товаров.

# Пример:
# Python

# cart = ShoppingCart()
# cart.add_item("Phone", 1000)
# cart.add_item("Case", 100)
# cart.show_items()   # Phone - 1000, Case - 100
# print(cart.total()) # 1100
# items = {
#     "apple": 100,
#     "banan": 50 
#     }

# class ShoppingCart:
#     def __init__(self, items):
#         self.items = items

#     def add_item(self): 
#         product = input("Введите название товара для добавления... ")
#         price = int(input("Укажите цену за товар..."))

#         self.items[product] = price        
#         print(f"Товар успешно добавлен... \n {items}")
        
#     def remove_item(self): 
#         product_remove = input("Введите название товара для удаления... ")

#         if product_remove in self.items:
#             del self.items[product_remove]
#             print(f"Вы удалили товар \'{product_remove}\' остаток \n {items}")

#         else:
#             print(f"Продукт не найден...")             

#     def total(self):
#         print(sum(self.items.values()))
        

#     def show_items(self):
#         key_list = []

#         for key in self.items.keys():
#             key_list.append(key)

#         print(key_list) 



# result = ShoppingCart(items)    
# result.add_item()
# result.remove_item()
# result.total()
# result.show_items()
# ================================================================================================================

# 2. Класс Dice

# Создай класс Dice, у которого есть:
# метод roll() — возвращает случайное число от 1 до 6;
# метод roll_many(n) — бросает кубик n раз и возвращает список чисел.

# Пример:
# Python

# d = Dice()
# print(d.roll())        # случайное число 1-6
# print(d.roll_many(5))  # список из 5 случайных чисел

# from random import randint
# from_num = int(input("Укажите начало от какого чилса начинается... "))
# to_num = int(input("Укажите конец от какого чилса заканчивается... "))

# class Dice:

#     def __init__(self, start, stop):
#         self.start = start
#         self.stop = stop

#     def roll(self):
#         first_result =  randint(self.start, self.stop)  
#         print(f"Случайное число от {self.start} до {self.stop} бот выбрал число: {first_result}")     

#     def roll_many(self, other):
#        nums = []

#        for iteration in range(other):
#             second_result =  randint(self.start, self.stop)
#             nums.append(second_result)

#        print(f"Список из {other} случайных чисел: {nums}")

# d = Dice(from_num, to_num)
# d.roll()
# d.roll_many(5)
# ================================================================================================================

# 3.  Класс Student
# Создай класс Student, у которого есть:
# атрибуты: name, grades (список оценок);
# метод add_grade(grade) — добавляет оценку;
# метод average() — возвращает средний балл;
# метод is_passed() — возвращает True, если средний балл ≥ 60.

#  Пример:
# Python

# s1 = Student("Ali")
# s1.add_grade(70)
# s1.add_grade(50)
# s1.add_grade(90)
# print(s1.average())    # 70.0
# print(s1.is_passed())  # True

# class Student:
    
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades 

#     def add_grade(self, add_gr):
#         self.grades.append(add_gr)
#         print(self.grades)

#     def average(self):
#         result = sum(self.grades) / len(self.grades)
#         return result

#     def is_passed(self):
#         print(f"Результат чило средне арифметическое равна: {self.average()}")

#         if self.average() >= 60:
#             print(True)
#         else:
#             print(False)    

# result = Student("Ali", grades = [50, 20])
# result.add_grade(40)
# result.average()
# result.is_passed()        
# ================================================================================================================