# Урок № 7 (15.07.2025)
# Повторение LIST
# Новая тема append

# Дом задание
#  Задача № 1 (Фибаначчи)
# WHILE
# f1 = 1
# f2 = 1
# num = int(input("Введите число "))

# print(f1, f2, end=" ")
# while num > 2:
#     f1, f2 = f2, f1 + f2
#     print(f2, end=" ")
#     num -= 1


# FOR
# f1 = 1
# f2 = 1
# num = int(input("Введите число "))
# print(f1, f2, end=" ")

# for i in range(2, num):
#     f1, f2 = f2, f1 + f2
#     print(f2, end=" ")
#     num -= 1


#  Последннее число ряда
# f1 = 1
# f2 = 1
# num = int(input("Введите число "))


# for i in range(2, num):
#     f1, f2 = f2, f1 + f2
# print(f2)


#  до определенного числа
# f1 = 1
# f2 = 1
# num = int(input("Введите число "))
# print(f1, f2, end=" ")

# while f2 < num:
#     print(f2, end=" ")
#     f1, f2 = f2, f1 + f2


#  Задача № 2 (Самое часто встречаемое число в рандоме)
# arr = []
# from random import randint

# for i in range(20):
#     a = randint(1, 10)
#     arr.append(a)
# print(f"Случайный массив на 20 чисел в диапазоне (от 1 до 10): \n{arr}")

# total_arr = []

# for i in arr:
#     new_arr = []

#     for j in arr:
#         if i == j:
#             new_arr.append(j)

#     if new_arr not in total_arr:
#         total_arr.append(new_arr)


# max_group = []

# for k in total_arr:
#     if len(k) > len(max_group):
#         max_group = k

# print(f"Самый часто встречаемый элемент: {max_group} ")
# print(f"Встречается в массиве всего: {len(max_group)} раз ")


# ФИБОНАЧЧИ метод учителя
# a = 0
# b = 1
# c = 0
# arr = []
# for i in range(1, 14):
#     c = a + b
#     a = b
#     b = c
#     arr.append(c)
# print(arr)    