# Урок № 17 (функции def)
# Новая тема

# Пример № 1
# example = input("Введите пароль...")


# def chek_password(password):
#     if len(password) >= 8 and not password.isdigit() and not password.isalpha():
#         print("Пароль надежный ")

#     else:
#         print("Пароль ненадежный ")

# chek_password(example)


# Пример № 2
# first = int(input("Введите первое число: "))
# second = int(input("Введите второе число: "))
# oper = input("Введите оператор: ")


# def calculate(a, b, operator):
#     if operator == "+":
#         print(a + b)

#     elif operator == "-":
#         print(a - b)

#     elif operator == "/":
#         print(a / b)

#     elif operator == "*":
#         print(a * b)

#     elif operator == "//":
#         print(a // b)

#     elif operator == "**":
#         print(a ** b)


# calculate(first, second, oper)


# Пример № 2 Вариант другой
# def calculate(a, b, operator):
#     if operator == "+":
#         print(a + b)

#     elif operator == "-":
#         print(a - b)

#     elif operator == "/":
#         print(a / b)

#     elif operator == "*":
#         print(a * b)

#     elif operator == "//":
#         print(a // b)

#     elif operator == "**":
#         print(a ** b)


# calculate(4, 5, "/")
# calculate(4, 5, "+")
# calculate(4, 5, "-")


# Дом работа
# Задание № 1: -----------------------------------------------------------------------------------------------------
# Напиши функцию get_even_numbers(numbers), которая принимает список чисел и возвращает только чётные числа.
# example = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# def get_even_numbers(numbers):
#    for num in numbers:
#         if num % 2 == 0:
#             print(num)

# get_even_numbers(example)



# Задание 2: -----------------------------------------------------------------------------------------------------
# Напиши функцию count_letters(text), которая возвращает словарь, где ключ — буква, значение — сколько раз она встречается в тексте.
# example = input("Введите текст... ")

# def count_letters(text):
#     new_dict = {}

#     for letters in text:
#         if letters in new_dict:
#             new_dict[letters] += 1
#         else:
#             new_dict[letters] = 1    
   
#     print(new_dict)

# count_letters(example)    



# Задание 3: -----------------------------------------------------------------------------------------------------
# Напиши функцию login(users, username, password), которая принимает список словарей с пользователями и проверяет:
# Если логин и пароль совпадают — вернуть "Доступ разрешён"
# Иначе — "Неверный логин или пароль"
# users = [
#     {"username": "hoji", "password": "123"},
#     {"username": "ali", "password": "456"}
# ]

# example_username = input("Введите логин ")
# example_password = input("Введите пароль ")

# def login(userss, username, password):
   
#     for elem in userss:
#         if elem["username"] == username and elem["password"] == password:
#             return "Доступ разрешен"
      
#     return "Неверный логин или пароль"     


# print(login(users, example_username, example_password))





# Задание 4: -----------------------------------------------------------------------------------------------------
# Напиши функцию remove_duplicates(items), которая принимает список и возвращает новый список без повторяющихся элементов.

# Пример:
# print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))
# [1, 2, 3, 4, 5]
# elements = [1, 2, 2, 3, 4, 4, 5]

# def remove_duplicates(items):
#     result = []

#     for elem in items:
#         if not elem in result:
#             result.append(elem)

#     print(result) # [1, 2, 3, 4, 5]

# remove_duplicates(elements)     

