# Урок № 10 (22.07.2025)
# Новая тема TUPLE(кортеж), SET (множество)
# lis = [] # list()
# tup = () # tuple()
# set = {}

# Пример № 1
# example = ["asa", 1, 10, "asas", True]
# sett = set()

# for i in example:
#     sett.add(i)

# print(sett)

# Преобразование print()
# example = ["asa", 1, 10, "asas", True]
# print(set(example)) # преопределение из list в set


# Пример № 2
# Найдите пересечения двух множеств
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}

# set_intersection = set1.intersection(set2)
# print(set_intersection) # {4, 5}


# Пример № 3 уникальные значения
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}

# set_union = set1.union(set2)
# print(set_union) # {1, 2, 3, 4, 5, 6, 7, 8}


# Пример № 4
# t = ("python", "js", "c++")

# for i in t:
#     print(f"Длина элемента {i} равна: {len(i)} ")


# len("python")


# # Работа над ошибками
# for i in range(10):
#     stri += "\n"
#     for j in range(10):
#         if i == 0 or i == 9 and j == 0 or j == 9:
#             stri += "1"
#         else:
#             srti += "0"
#     print(stri)


# Дом работа
# Задача № 1_________________________________________

# arr_str = ""
# count = 0
# from random import randint

# for i in range(4):
#     line = "\n"

#     for j in range(4):
#         a = randint(1, 10)

#         if a % 2 == 0:
#             count += 1

#         line += f"{a} "
#     arr_str += line

# print(f"Исходный массив: {arr_str}")
# print()
# print(f"Количество четных числел равна: {count} шт")


# Задача № 2_______________________________________________________________________________________________
# global_arr = list()
# from random import randint

# for i in range(5):
#     arr = list()

#     for j in range(7):
#         a = randint(1, 99)
#         arr.append(a)
#     global_arr.append(arr)

# for example in global_arr:
#     print(*example)
# print()

# # Второй этап (Продолжение)
# total_top_arr = list()  # Для порядок добавления значений топовых чисел
# arr_first_index = list()  # Для порядок добавления индексов топовых чисел

# for k in global_arr:
#     top1 = 0
#     z = 0

#     for n in range(len(k)):
#         if k[n] > top1:
#             top1 = k[n]
#             z = n

#     total_top_arr.append(top1)
#     arr_first_index.append(z)

# # Третий этап (Продолжение)
# top_one_result = total_top_arr[0]
# i = 0
# for q in range(len(total_top_arr)):
#     if total_top_arr[q] > top_one_result:
#         top_one_result = total_top_arr[q]
#         i = q

# print(f"Маскимальное число в массиве: {top_one_result}")
# print(f"Номер элемента: {i, arr_first_index[i]} ")


# Задача № 3________________________________________________________________________________________________________
# number_general_line = int(
#     input("Введите число для  заполнения главной диоганали матрицы: ")
# )
# number_others_matrix = int(
#     input("Введите число для заполнения остаьной части матрицы: ")
# )

# size = 10

# for i in range(size):
#     for j in range(size):
#         if i == j or i + j == size - 1:
#             print(number_general_line, end="  ")

#         else:
#             print(number_others_matrix, end="  ")

#     print()


# Задача № 4 ________________________________________________________________________________________________________

# Первый этап крыша
# arr2 = ""

# for i in range(4, -1, -1):
#     qq = "\n"
#     for j in range(10):
#         if i == j or i + j == 9:
#         # if i <= j <= 9 - i: # Покраска крыши
#             qq += " x "

#         else:
#             qq += "   "
#     arr2 += qq

# print(arr2)

# # Второй этап стена
# arr = str()

# for i in range(10):
#     aa = "\n"
#     for j in range(10):
#         if i == 0 or i == 9 or j == 0 or j == 9:
#             aa += " x "
#         elif 2 <= i <= 4 and 1 <= j <= 3:
#             aa += " x "
#         elif 2 <= i <= 4 and 6 <= j <= 8:
#             aa += " x "
#         elif 6 <= i <= 8 and 3 <= j <= 6:
#             aa += " x "
#         else:
#             aa += "   "

#     arr += aa

# print(arr)


