# Урок № 11 (24.07.2025)
# Новая тема STRING (Строка)

# Способ № 1
# s = "qwerty"
# print(s, type(s)) # qwerty <class 'str'>

# Способ № 2
# s = 'qwerty'
# print(s, type(s)) # qwerty <class 'str'>

# Способ № 3 '''     '''
# s = '''qwerty
# qwerty
# qwerty
# qwerty'''
# print(s, type(s))  # qwerty <class 'str'> # без \n


# Способ № (Перенос сторки) '' '' ''     '' '' ''
# s = """qwerty
# qwerty
# qwerty
# qwerty \n """
# print(s, type(s))  #


# Способ №  '' '' ''     '' '' ''
# s = """qwerty
# qwerty
# qwerty
# qwerty \n qwqwqw
# \t \t1w1w1w"""


# print(s, type(s))  #

# Ковычки "(' ')"  '(" ")'
# text = "qwerty 'python'"
# print(text)

# Слеш
# s = "\\"
# print(s) # \

# Разное расположение символов
# S = "s\np\ta\nbbb"
# print(S)


# Пример № 1
# Дом работа
# Задача № 1
# Напишите программу, которая выводит на стандартном экране декоративную строчку и четверостишие
# aa = "_ _ _"
# bb = "* * *"
# dd = aa + bb + aa + bb + aa + bb + aa + bb + aa
# cc = "\nУнылая пора! Очей очерванье! \nПриятная мне твоя прошальная краса- \nЛюблю я пышное природы цвядвнье, \nВ багрец и золото одетые леса. \n \n                                А. С. Пушкин "
# print(dd, cc)


# Задача № 1
# Напишите программу, которая выводит на стандартном экране декоративную строчку и четверостишие
# aa = "_ _ _ * * *"
# dd = aa * 4
# cc = '''\nУнылая пора! Очей очерванье!
# Приятная мне твоя прошальная краса-
# Люблю я пышное природы цвядвнье,
# В багрец и золото одетые леса. \n\n\t\t А. С. Пушкин '''
# print(dd, cc)


# Задача № 2
# text = "Hello, World!"
# # Результат: "Hello

# print(text[0:5])


# Задача № 3
# Вывести строку без первого и последнего символа
# text = "abcdef"
# # Результат: "bcde"

# print(text[1:-1])

# Задача № 4
# text = "abcdef"
# print(text[::-1]) # fedcba

# Задача № 5
# aa = "aeiou"
# bb = "qwerty"

# result = ""

# for i in bb:
#     if i not in aa:
#         result += i


# print(result)

# Дом работа
# Задача № 1____________________________________________________________

# example = input("Введите римские цифры c большими буквами: ")
# roman_numbers = ["I", "V", "X", "L", "C", "D", "M"]
# roman_values = [1, 5, 10, 50, 100, 500, 1000]

# total = list()
# result = 0

# for q in range(len(example)):
#     for w in range(len(roman_numbers)):
#         for e in range(len(roman_values)):
#             if example[q] == roman_numbers[w] and w == e:  # Проверяем по значениям и по индексу что бы найти значение число
#                 total.append(roman_values[e])

# for r in range(len(total)):
#     if r < len(total) - 1 and total[r] < total[r + 1]: # 1 проверка есть ли число после меня, и 2 проверка являюсь ли я меньше чем следующий
#         result -= total[r] # -знаечние
#     else:
#         result += total[r] # знаечние 

# print(f"Результат: {result}")  # математическая формула решения (-значение + значение)




# Задача № 2_____________________________________________________________________
# slovo = input("Введите слово: ")
# example = list()

# for i in slovo:
#     example.append(i)

# example.sort()
# print(*example)

# Задача № 3_______________________________________________________________
# text = input("Введите текст: ")
# print(text)
# bykva = input("Введите букву для образца поиска: ")
# print(bykva)
# change = input("Введите букву чем заменить: ")
# print(change)
# result = ""

# for i in text:

#     if bykva in text:
#         if i == bykva:
#             result += change

#         else:
#             result += i
#     else:
#         print(f"Буква {bykva} нет в этом списке")
#         break

# print(result)


# Задача № 4_______________________________________________________________
# name = input("Введите Ваше имя: ")
# print(
#     f"""{name}
# Здравствуй {name}!"""
# )


# while True:
#     password = input('Введите пароль: "* * *" ')

#     if password != "sobaka":
#         print(
#             f"""{password}
# Пароль введен неверно! """
#         )
#         print("Введите еще раз пароль: ")
#     else:
#         print(
#             f"""{password}
# Пароль введен верно. Добро пожаловать!!! """
#         )
#         break
