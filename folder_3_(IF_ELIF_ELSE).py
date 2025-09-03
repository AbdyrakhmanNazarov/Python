# Урок № 3 (05.07.2025)
# Новая тема if, elif, else

# if True:
#     print(True)

# if 5 == 5: print(True) # True

# if 5 > 4: print(True)  # True

# if "" == False: print(True)  # True


# Else
# if False:
#     print(True)
# else:
#     print(False)  # False


# condition = False
# if condition:
#     print(True)
# else:
#     print(False) # False


# num = int(input("Enter the number: "))
# if num > 5:
#     print("The number is bigger than 5 ")
# else:
#     print("The number is smaller than 5 ")


# is_full = True
# if is_full:
#     print("Yes") # Yes
# else:
#     print("No")

# is_full = False
# if is_full:
#     print("Yes")
# else:
#     print("No") # No


# Задача # 1
# year = 1703

# question = int(input("В каком году был основан Санкт Питербург? "))
# print(question)
# if year == question:
#     print("Вы ответили правильно ")
# else:
#     print("Вы ошиблись! Год основан - 1703")


# Задача № 2
# true_unswer = 2

# question = int(
#     input(
#         "Кто автор сказки Аленький цветочек? \n1) П. Бажов \n2) С. Аксаков \n3) В. Катаев \nВведите ваш ответ: "
#     )
# )

# print(question)
# if question == true_unswer:
#     print("Правильно! ")
# else:
#     print("Вы все преепутали")

# num1 = 5
# num2 = 10
# if num1 != num2:
#     print("Yes")  # Yes

# num1 = 5
# num2 = 10
# if not num1 == num2:
#     print("Yes")  # Yes


# elif
# num = int(input("Введите число "))
# if num > 100:
#     print("Число больше 10")
# elif num < 100:
#     print("Число меньше 100")
# else:
#     print("Чмсло 100")


# and or
# num = int(input("Введите число "))
# if num > 10 or num == 10:
#     print("Yes")
# elif num < 10 and num < 0:
#     print("No")


# Дом работа
# Задача № 1
# jyraf_s = float(input("Введите показатели скорости Жирафа "))
# print("Скорость Жирафа равно: ", jyraf_s)
# jyraf_t = int(input("Введите показатели время Жирафа "))
# print("Время Жирафа равно: ", jyraf_t)
# jyraf_v = jyraf_s / jyraf_t
# print("Результат растояния Жирафа сотсавляет: ", jyraf_v, "метров")

# rabbit_s = float(input("Введите показатели скорости Зайца "))
# print("Скорость Зайца равно: ", rabbit_s)
# rabbit_t = int(input("Введите показатели время Зайца "))
# print("Время Зайца равно: ", rabbit_t)
# rabbit_v = rabbit_s / rabbit_t
# print("Результат растояния Зайца сотсавляет: ", rabbit_v, "метров")

# if jyraf_v != rabbit_v:
#     if jyraf_v > rabbit_v:
#         print("Победил Жираф")
#     else:
#         print("Победил Заяц")
# else:
#     print("Победила дружба")


# Задача № 2
# time_call = int(input("Введите длительность разговора (целое количество минут) "))
# print(time_call)
# day_week = int(input("Введите день недели: 1-пн, 2-вт ... 7-вс "))
# print(day_week)
# cost = 2.30
# sale = 20

# if day_week == 6 or day_week == 7:
#     print(
#         "Вам предостовляется скидка 20 % \nСтоимость разговора ",
#         (time_call * cost) - ((time_call * cost) * sale / 100),
#         "руб",
#     )
# elif day_week <= 0 or day_week >= 8:
#     print("Вы ввели неправильный число день недели")
# else:
#     print("Стоимость без скидки ", time_call * cost, "руб")


# Задача № 3
# hight = int(input("Введите Ваш рост в см "))
# print("Ваш рост: ", hight, "см")
# mass = int(input("Введите Ваш вес в кг "))
# print("Ваш вес: ", mass, "кг")
# flag_number = 100

# if hight - mass != flag_number:
#     if hight - mass < flag_number:
#         print("Ва нужно похудеть на ", flag_number - (hight - mass), "кг")
#     elif hight - mass > flag_number:
#         print("Ва нужно поправиться на ", (hight - mass) - flag_number, "кг")
# else:
#     print("Ваш вес и рост оптимален, Так держать! ")


# Задача № 4
# age = int(input("Введите возраст сотрудника "))
# print("Возраст ", age, "лет")
# work_year = int(input("Введите стаж работы "))
# print("Стаж ", work_year, "год работы")

# if age > 0 and age < 40 and work_year > 5:
#     print("Принимаем ")
# else:
#     print("НЕ принимаем ")