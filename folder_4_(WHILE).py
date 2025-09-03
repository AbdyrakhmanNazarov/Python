# Урок № 4 (08.07.2025)
# новая тема while

# Задача № 1
# Условие Задание 1. while Напиши программу, которая выводит числа от 1 до 10

# i = 1

# while i <= 10:
#     print(i)
#     i += 1


# Задача № 2
#  Условие Задание 2. Выведи все чётные числа от 1 до 20.

# i = 1

# while i <= 20:
#     if i % 2 == 0:
#         print(i)
#     i += 1


# Задача № 3
#  Условие  Обратный отсчёт Напиши программу, которая считает от 5 до 1.
# i = 5

# while i >= 1:
#     print(i)
#     i -= 1


# Задача № 4
# Условие — Печатаем приветствие Пусть пользователь введёт число n. Программа должна вывести Привет! n раз.

# total = int(input("Введите любое число "))
# i = 0

# while i <= total:
#     print("Привет! ")
#     i += 1


# Задача № 5
# Условие — Сумма чисел от 1 до 10 Посчитай сумму чисел от 1 до 10 и выведи результат.

# num = int(input("Введите число "))
# i = 1
# total = 0

# while i <= num:
#     total += i
#     i += 1
# print(total)


# Задание дома
# Задача № 1
# Условие Пользователь вводит числа
# Пусть программа спрашивает у пользователя числа, пока он не введёт 0.
# После этого программа должна написать Конец!.

# while True:
#     number = int(input("Введите любое число "))
#     if number == 0:
#         print("Конец ")
#         number == 1 # break
#     else:
#         number = int(input("Введите любое число "))


# Задача № 2
# rastoyanie = 10
# uslovnoe_rastoyanie = 200
# every_day = 1
# total_rastoyanie = 0


# number = float(input("Введите процент Р "))

# while total_rastoyanie <= uslovnoe_rastoyanie:
#     total_rastoyanie += rastoyanie
#     total_rastoyanie += total_rastoyanie * number / 100
#     every_day += 1
# print(
#     f"Суммарный пробег сотавил {total_rastoyanie} км \nЛыжник бегал {every_day} дней "
# )


# Задача № 3
# dollar = int(input("Введите количество долларов "))
# bank_p = float(input("Введите банковский процент "))
# flag = 1000000
# year = 0

# while dollar < flag:
#     dollar += dollar * bank_p / 100
#     year += 1
# print(f"Вы станете миллионером всего через: {year} лет ")


# Задача № 4
# save = int(input("Введите имеющуюся в наличии сумму сбережений "))
# print(save)
# get = int(input("Введите сумму который получает студент стипендию "))
# print(get)
# give = int(input("Введите сумму который расхродует студент на проживание "))
# print(give)
# month_p = 3
# month = 1


# while save > 0:
#     save += get
#     save -= give
#     give += give * month_p / 100
#     month += 1
# print(f"Студент может прожить еще {month} месяцев ")
