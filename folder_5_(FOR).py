#  Урок № 5 (10.07.2025)
# For (Новая тема) wbrk
# range(start, stop, step) принимает 3 аргумента можно и 1 или 2
# len() показывает длину строки str в виде числа int

# for num in range(1, 10, 3):
#     print(num) # 1 4 7

# Пример № 1
# text = "Hojyakbar"
# print(len(text)) # 9 (число)


# Пример № 2
# name = "Hojyakbar"
# for letter in range(len(name)):
#     print(letter) # 0 1 2 3 4 5 6 7 8


# Пример № 3
# name = "Hojyakbar"
# for letter in name:
#     print(letter) # H o j y a k b a r


# Пример № 4
# name = "Hojyarbar"
# print(name[0]) # H


# Задание 1 — for по строке
# Пусть пользователь введёт слово, а программа выведет каждую букву на новой строке.

# slovo = input("Введите текст ")

# for letter in slovo:
#     print(letter)


# Задание 2 — Обратный порядок
# Выведи числа от 10 до 1 с помощью for.

# for num in range(10, 0, -1):
#     print(num)


# for num in range(0, 10):
#     if num % 2 == 0:
#         print(num) # 0 2 4 5 6 8


# for num in range(10, 0, -1):
#     if num % 2 == 1:
#         print(num) # 9 7 5 3 1


# Задание 3 — Сумма чисел
# Посчитай сумму всех чисел от 1 до 100 и выведи результат.
# total = 0

# for i in range(1, 101, 1):
#     total += i
# print(total)


# Дом работа
# Задание 1 посторить таблицу Цельсий и Фаренгейт
# farengeit_start = 32.0
# farengeit_step = 1.8
# farengeit = 0

# for celciy in range(0, 31, 1):
#     farengeit = farengeit_start + (celciy * farengeit_step)
#     print("Цельций", celciy, "Фаренгейт", farengeit)


# Задание 2 — Найти сумму чётных чисел
# Напиши программу, которая считает сумму всех чётных чисел от 1 до 100 и выводит её.

# total = 0
# for i in range(1, 101):
#     if i % 2 == 0:
#         total += i
# print(total) # 2250

# Задание 3 — Фигурка из *
# Напиши программу, которая с помощью for печатает такую лестницу:
# *
# **
# ***
# ****
# *****

# number = int(input("Введите любое число "))
# for i in range(1, number+1):
#     print("*" * i)


# Задание 4 — Наоборот
# Пусть пользователь введёт слово.
# Программа должна вывести это слово наоборот (без [::-1] — использовать только for).
# slovo = input("Введите любое слово ")
# total = ""

# for i in range(len(slovo) - 1, -1, -1):
#     total += slovo[i]
# print(total, end=" ")


# Задание 5 — Сумма цифр
# Пусть пользователь введёт число.
# Программа должна посчитать сумму всех его цифр.
# Например, 123 → 1+2+3 = 6.

# number = int(input("Введите любые числа "))
# total = 0

# while number > 0:
#     digit = number % 10
#     total += digit
#     number = (number - (number % 10)) / 10
# print(int(total))

# Задание 5 
# Более удобный вариант
# number = input("Введите любые числа ")
# total = 0

# for i in number:
#     total += int(i)
# print(total)