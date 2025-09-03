# Урок № 22 (19.08.2025)
# Модули

# Пример № 1
# Найти площадь круга радиусом r (пусть вводят с клавиатуры).
# S = pi * r2
# import math

# example = int(input("Введите число радиуса, что бы найти площадь круга... "))
# s = (math.pi * (example ** 2))
# print(s)
# ================================================================================================


# 2. Написать программу, которая создаёт папку test, а потом удаляет её.
# import os
# name_folder = input("Введите название папки для создания... ")
# os.mkdir(name_folder)

# delete_folder = input("Введите название папки для удаления... ")
# if delete_folder == name_folder:
#     os.rmdir(delete_folder)
# ================================================================================================


# 3. Вывести список всех файлов в текущей папке.
# import os
# result = os.listdir()
# for element in result:
#     print(element)
# ================================================================================================


# ------------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------------
# Дом работа
# 1. OS — файловая система
# Написать программу, которая:
# Создаёт папку students
# Внутри создаёт 5 файлов student1.txt, …, student5.txt
# В каждый файл записывает случайное число (от 1 до 100)
# Потом проходит по всем файлам и выводит их содержимое.
# import os
# from random import randint
# import shutil

# os.makedirs("students", exist_ok=True)

# for count_file in range(1, 6):
#     file = os.path.join("students", f"student{count_file}.txt")

#     with open(file, "w") as f:
#         number = randint(1, 100)
#         f.write(f"{number}")

# for count_file in range(1, 6):
#     file = os.path.join("students", f"student{count_file}.txt")

#     with open(file, "r") as f:
#         example_number = f.read()
#         print(f"{file} = {example_number}")

# shutil.rmtree("students")

# ================================================================================================

# 2. Комбинированная
# Сделать «мини-игру»:
# Компьютер выбирает случайное число от 1 до 100 (random.randint).
# Пользователь должен его угадать.
# На каждую попытку тратится «энергия» (начинается с 10 единиц).
# Если энергия закончилась → игра проиграна.
# Если угадал → вывести сколько попыток ушло.

# from random import randint

# number = randint(1, 100)
# total_step = 10
# count = 0

# while count < total_step:

#     example = int(input("Введите любое число от 1 до 100... "))
#     count += 1

#     if example != number:
#         print(f"Попробуйте еще раз, у Вас еще остатется {total_step - count} попыток...")

#     else:
#         print(f"Вы разгадали число {number}, правильно! при {total_step - count} попытке")

# else:
#     print(f"К сожалению за 10 попыток вы не угадали так как число разгадки было {number}...")

# ================================================================================================

# 3. Math + OS
# Программа ищет все .txt файлы в папке.
# В каждом файле числа разделены пробелами.
# Нужно вычислить среднее арифметическое всех чисел во всех файлах.

# import os
# road = r"C:/Users/TechLine/Desktop/Практика Py/lesson22"
# result = []

# for root, dirs, files in os.walk(road): 
#     for find_txt in files:
#         if find_txt.endswith(".txt"):
#             aa = os.path.join(root, find_txt)
#             result.append(aa)

# # print("Найденные txt файлы:", result) 
# # ------------------------------------------------------------------ Нашли тхт файлы внутри определенной папки
# numbers = []

# for elem in result:   
#     # print(f"\nСодержимое файла: {elem}")

#     with open(elem, "r", encoding="utf-8") as f:
#         for line in f:       
#             # print(line.strip())

#             for elem in line.split():
#                 if elem.isdigit():
#                     numbers.append(int(elem))

# print(numbers) 
# # ------------------------------------------------------------------ Показали данные внутри определенного тхт файлов
# total = 0

# for num in numbers:
#     total += num

# res = total / len(numbers)
# print(f"Результат средне арифметичесое число равна: {res} ")
# # ------------------------------------------------------------------ Находим средне арифметическое
# # ================================================================================================

# 4. Random — генератор паролей
# Сделать программу, которая:
# спрашивает длину пароля у пользователя
# генерирует пароль из букв, цифр и спецсимволов
# запрещает повторяющиеся символы
# from random import choice

# example = int(input("Введите число указав длину пароля... "))

# letters = list("abcdefghijklmnopqrstuvwxyz")
# numbers = list("0123456789")
# symbols = list("!\"#$%&'()*+,-./")

# all_str = letters + numbers + symbols
# password = ""

# for i in range(example):
#     aa = choice(all_str)
#     if aa not in password:
#         password += aa

# print(f"Длина вашего пароля {example} и придуманный ваш пароль {password}") 

# ================================================================================================



