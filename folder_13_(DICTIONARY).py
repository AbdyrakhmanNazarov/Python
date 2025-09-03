# Урок № 13 (29.07.2025)
# Новая тема dictionary (Словарь)


# Пример № 1 ____________________________________________
# student = {
#     "name" : "Абдырахман",
#     "age" : "32",
#     "group" : "Backend15"
# }

# # for i in student:
# #     print(i, student[i])

# for key, value in student.items():
#     print(key, value)

# Пример № 2 _________________________________________________
# example = input("Введите ключ и значение: ")
# aa_example = example.split()
# result = {}

# for i in range(0, len(aa_example), 2):
#     key = aa_example[i]
#     value = aa_example[i + 1]
#     result[key] = value

# print(result)


# # Пример № 3 ________________________________________________
# number = {"a": 123, "b": 100, "c": 50}
# new_number = dict()
# for key, value in number.items():
#     new_number[key] = value * 5

# print(new_number) # {'a': 615, 'b': 500, 'c': 250}


# # Пример № 4 ________________________________________________
# Проверь, есть ли ключ ("admin") в словаре.
# Если нет — добавь "admin": False.

# restrang = {
#     "director":"Anna",
#     "manager":"Igor",
#     "staff":"Mariya",
#     "waiter":"Nikita",
#     # "admin":"here"
#             }

# if "admin" in restrang:
#     print(True)
# else:
#     restrang["admin"] = False
#     print(restrang)


# Дом работа____________________________________________________________________________________________________
# Задача 1: Подсчёт частоты символов
# Пользователь вводит строку. Посчитай, сколько раз каждый символ встречается в строке и выведи это в виде словаря.
# Ввод: "hello"
# example = input("Введите слово: ")
# new_dict = {}

# for letter in example:
#     if letter in new_dict:
#         new_dict[letter] +=1
#     else:
#         new_dict[letter] = 1   

# print(new_dict) # Вывод: {'h': 1, 'e': 1, 'l': 2, 'o': 1}


    


# Задача 2: Объединение словарей________________________________________________________________________________
# Дано два словаря. Объедини их в один. Если ключ повторяется — суммируй значения.
# Python
# dict1 = {'a': 3, 'b': 5}
# dict2 = {'a': 2, 'c': 7}
# result = {}

# for keys1, values1 in dict1.items():
#     result[keys1] = values1

# for keys2, values2 in dict2.items():
#     if keys2 in result:
#         result[keys2] += values2
#     else:
#         result[keys2] = values2


# print(result) # Результат: {'a': 5, 'b': 5, 'c': 7}


# Задача 3: Самое длинное значение______________________________________________________________________________
# Дан словарь с ключами — именами студентов и значениями — их любимые предметы (строка). Найди студента с самым длинным любимым предметом.
# Python
# students = {
#     "Ali": "math",
#     "Lena": "philosophy",
#     "Sasha": "physics",
# }
# find_student = {}
# top_value = 0

# for keys, values in students.items():    
#     value = len(values)

#     if top_value < value:
#         top_value = value


# for keys2, values2 in students.items():
#     if len(values2) == top_value:
#         find_student[keys2] = values2

# print(find_student)  # Результат: Lena → philosophy


# Задача 4: Инвертировать словарь___________________________________________________________________________________
# Дан словарь. Поменяй ключи и значения местами.
# Python

# original = {'a': 1, 'b': 2, 'c': 3}
# result = {}

# for keys, values in original.items():
#     key = values
#     value = keys
#     result[key] = value

# print(result) # Результат: {1: 'a', 2: 'b', 3: 'c'}
