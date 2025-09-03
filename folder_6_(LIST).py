# Урок № 6 (12.07.2025)
# list список (как массив в JS)

# Пример № 1
# nums = [89, 100, 2323, 65]
# for i in range(len(nums)):
#     print(i, nums[i])

# Задача № 1
# matrix = [
#     [12, 100, 23, 90],
#     [1, 87, 332, 190],
#     [12, 100, 23, 90],
# ]
# print(matrix[1][-1]) # 190

# Задача № 2
# matrix = [
#     [12, 100, 23, 90],
#     [1, 87, 332, [150, 151, -10]],
#     [12, 100, 23, 90],
# ]
# print(matrix[1][-1][-1]) # - 10

# Задача № 3
# movies = ["Prison_break", "Lost", "LAPD"]
# for i in movies:
#     print("мой любимй фильм: ",i,",")

# Задача № 4
# movies = ["Prison_break", "Lost", "LAPD"]
# qwerty = "Мой любимй фильм: "
# for i in movies:
#     print(qwerty, i)


# Задача № 5
# Найти самый наименьший
# Метод учителя
# nums = [12, 100, 23, 90, 3, 1]
# smallest_num = 0

# for i in range(len(nums)):
#     smallest_num = nums[i]
#     # print(nums[i], nums[i-1])
#     if i > 0 and smallest_num > nums[i-1]:
#         smallest_num = nums[i-1]

# print(smallest_num)


# Метод for
# nums = [12, 100, 23, 90, 3, 1]
# min_num = nums[0]

# for num in nums:
#     if num < min_num:
#         min_num = num

# print("Самое наименьшее число:", min_num)


# Метод с использованием метода min()
# nums = [12, 100, 23, 90, 3, 1]
# min_num = min(nums)
# print("Самое наименьшее число:", min_num)


# Дом работа
# Задача № 1
# day = 7
# total = 0.0

# for i in range(day):
#     temp_week = float(input("Введите температуру воздуха за неделю ежедневно "))
#     total += temp_week
# print("Средняя температура за неделю:", total / day)

# Вариант более просторный
# days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
# total = 0.0

# for i in days:
#     temp_week = float(input(f"Введите температуру воздуха за {i}: "))
#     total += temp_week
# print("Средняя температура за неделю:", total / len(days))


# Задача № 2
# from random import randint

# b = 1
# total = 0

# for i in range(15):
#     a = randint(1, 30)
#     print(a)
#     if a % 2 == 1:
#         total += b
# print(f"Количество нечетных элементов в массиве: {total} шт. ")


# Задача № 3
# number_start = int(input("Введите первый член прогрессии "))
# print(number_start)
# number_step = int(input("Введите шаг прогрессии "))
# print(number_step)
# number_stop = number_start + number_step * 10
# total = 0
# print("Арифметическая прогрессия: ")

# for i in range(number_start, number_stop, number_step):
#     total += i
#     print(i)

# print(f"Сумма прогресии равна: {total}")