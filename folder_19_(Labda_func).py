# Урок № 19 (12.08.2025)

# data = {"name": "Hoji", "age": 25, "city": "Bishkek"}

# def filter_dict(data, *args):
#     new_data = {}

#     for key in args:
#         new_data[key] = data[key]
#     return new_data

# print(filter_dict(data, "name", "city")) # {'name': 'Hoji', 'city': 'Bishkek'}


# Пример № 1 --------------------------------------------------------------------------------------
# names = ["Ali", "Vali", "Sami"]
# ages = [20, 21, 19]
# # Используй zip создай список строк вида: "Ali is 20 years old"

# zipped = zip(names, ages)
# # print(list(zipped)) # Не использовать

# new_list = []
# for name, age in zipped:
#     new_str = ""
#     new_str += f"{name} is {age} years old"
#     # print(new_str) # Не использовать
#     new_list.append(new_str)
# print(new_list) # ['Ali is 20 years old', 'Vali is 21 years old', 'Sami is 19 years old']


# Пример № 2 --------------------------------------------------------------------------------------
# numbers = [1, 2, 3, 4, 5, 6]
# Сначала отфильтруй только чётные, потом возведи в квадрат.

# numbers = [1, 2, 3, 4, 5, 6]
# new_list = []

# for num in numbers:
#     if num % 2 == 0:
#         new_list.append(num)

# # print(new_list) проверка отфильтровал четные

# result = map(lambda x: x * 2, new_list)
# print(list(result)) # [4, 8, 12]







# Дом работа ====================================================================================
# 1. Студенты и экзамены ------------------------------------------------------------------------
# У тебя есть:
# students = ["Ali", "Vali", "Sami", "John", "Tom"]
# math_scores = [56, 87, 45, 90, 77]
# english_scores = [68, 91, 50, 85, 80]
# Задание:
# Объедини три списка в один (zip)
# Используя map и lambda, вычисли средний балл каждого студента.
# С помощью filter оставь только тех, у кого средний балл ≥ 70.
# Отсортируй по убыванию среднего балла.

# students = ["Ali", "Vali", "Sami", "John", "Tom"]
# math_scores = [56, 87, 45, 90, 77]
# english_scores = [68, 91, 50, 85, 80]

# zipped = zip(students, math_scores, english_scores)
# # print(list(zipped)) # [('Ali', 56, 68), ('Vali', 87, 91), ('Sami', 45, 50), ('John', 90, 85), ('Tom', 77, 80)]
# mapped = map(lambda x: (x[0], (x[1] + x[2]) / 2), zipped)
# # print(list(mapped)) # [('Ali', 62.0), ('Vali', 89.0), ('Sami', 47.5), ('John', 87.5), ('Tom', 78.5)]
# filtered = filter(lambda x: x[1] >= 70, mapped)
# # print(list(filtered)) # [('Vali', 89.0), ('John', 87.5), ('Tom', 78.5)]
# sorted_languagues = sorted(filtered, key=lambda x: x[1], reverse=False)
# print(sorted_languagues) # [('Tom', 78.5), ('John', 87.5), ('Vali', 89.0)]



# 2. Товары и их наличие ------------------------------------------------------------------------
# products = ["Apple", "Banana", "Orange", "Mango"]
# prices = [1.2, 0.5, 0.8, 1.5]
# quantities = [5, 0, 7, 2]
# Задание:
# Объедини данные в список словарей вида
# {"name": ..., "price": ..., "quantity": ...}
# Убери товары, которых нет в наличии (quantity == 0).
# Отсортируй по цене (lambda в sorted).

# products = ["Apple", "Banana", "Orange", "Mango"]
# prices = [1.2, 0.5, 0.8, 1.5]
# quantities = [5, 0, 7, 2]

# zipped = zip(products, prices, quantities)
# result_zipped = list(zipped)
# # print(result_zipped) # [('Apple', 1.2, 5), ('Banana', 0.5, 0), ('Orange', 0.8, 7), ('Mango', 1.5, 2)]

# new_list = []
# for element in result_zipped:    
#     new_dict = {}
#     new_dict["name"] = element[0]
#     new_dict["price"] = element[1]
#     new_dict["quantity"] = element[2]
#     new_list.append(new_dict)

# # print(new_list) # [{'name': 'Apple', 'price': 1.2, 'quantity': 5}, {'name': 'Banana', 'price': 0.5, 'quantity': 0}, {'name': 'Orange', 'price': 0.8, 'quantity': 7}, {'name': 'Mango', 'price': 1.5, 'quantity': 2}]

# filterd = filter(lambda x: x["quantity"] > 0, new_list)
# result_filtered = list(filterd)
# # print(result_filtered) # [{'name': 'Apple', 'price': 1.2, 'quantity': 5}, {'name': 'Orange', 'price': 0.8, 'quantity': 7}, {'name': 'Mango', 'price': 1.5, 'quantity': 2}]

# sorted_fuction = sorted(result_filtered, key=lambda x: x["price"])
# print(sorted_fuction) # [{'name': 'Orange', 'price': 0.8, 'quantity': 7}, {'name': 'Apple', 'price': 1.2, 'quantity': 5}, {'name': 'Mango', 'price': 1.5, 'quantity': 2}]



# 3. Секретный шифр ------------------------------------------------------------------------
# letters = ["P", "y", "t", "h", "o", "n"]
# numbers = [5, 1, 4, 2, 6, 3]
# Задание:
# Объедини letters и numbers с помощью .
# Отсортируй по числу (lambda).
# Соедини буквы в одну строку.

# letters = ["P", "y", "t", "h", "o", "n"]
# numbers = [5, 1, 4, 2, 6, 3]

# sorted_function = sorted(numbers)
# # print(sorted_function) # [1, 2, 3, 4, 5, 6]

# zipped = zip(letters, sorted_function)
# result_zipped = list(zipped)
# # print(result_zipped) # ('P', 1), ('y', 2), ('t', 3), ('h', 4), ('o', 5), ('n', 6)]

# new_str = ""
# for element in result_zipped:
#     new_str += element[0]

# print(new_str) # Python



# 4. Статистика по словам ------------------------------------------------------------------------
# words = ["python", "java", "c++", "javascript", "go"]
# Задание:
# С помощью map создать список из кортежей (слово, длина слова).
# Используя filter, оставить только слова длиннее 4 символов.
# Отсортировать по длине слова по убыванию.

# languagues = ["python", "java", "c++", "javascript", "go"]

# mapped = map(lambda x: (x, len(x)), languagues)
# # print(list(mapped))
# filtered = filter(lambda x: x[1] > 3, mapped)
# # print(list(filtered))
# sorted_languagues = sorted(filtered, key=lambda x: x[1], reverse=True)
# print(sorted_languagues) # [('javascript', 10), ('python', 6), ('java', 4)]