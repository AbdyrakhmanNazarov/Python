# Дом работа
# 1. Парсер пользователей
# Условие:
# Дана JSON-строка с данными пользователей:
# JSON
# [
#     {"name": "Alice", "age": 25, "city": "London"},
#     {"name": "Bob", "age": 17, "city": "New York"},
#     {"name": "Charlie", "age": 30, "city": "Paris"}
# ]
# Задача:
# Вывести список имён всех пользователей, которым 18 и больше лет.
# Подсказка: использовать json.loads() и фильтрацию.

# import json

# file = open("C:/Users/TechLine/Desktop/Практика Py/json/JSON.json", "w")
# data =  [
#     {"name": "Alice", "age": 25, "city": "London"},
#     {"name": "Bob", "age": 17, "city": "New York"},
#     {"name": "Charlie", "age": 30, "city": "Paris"}
# ]
# json.dump(data, file, ensure_ascii=False, indent=4)
# file.close()


# file = open("C:/Users/TechLine/Desktop/Практика Py/json/JSON.json", "r")
# content = file.read()
# file.close() # Ошибка хххххххххххххххххххххххххххххх
# python_dict = json.loads(content)
# print(python_dict) # [{'name': 'Alice', 'age': 25, 'city': 'London'}, {'name': 'Bob', 'age': 17, 'city': 'New York'}, {'name': 'Charlie', 'age': 30, 'city': 'Paris'}]

# filtered = filter(lambda x: x["age"] > 18, python_dict)
# result_filter = list(filtered)

# for name in result_filter:
#     print(name["name"]) # Alice Charlie
# file.close() # Ошибка хххххххххххххххххххххххххххххх
# ===================================================================================================================================================


# 2. Изменение значений в JSON
# Условие:
# Есть JSON-строка с товарами:
# JSON

# [
#     {"name": "Laptop", "price": 1200},
#     {"name": "Phone", "price": 800}
# ]
# Задача:
# Увеличить цену каждого товара на 10%, а потом снова преобразовать данные в JSON-строку с отступами (pretty print).

# import json
# file = open("C:/Users/TechLine/Desktop/Практика Py/json/JSON.json", "w")
# data = [
#     {"name": "Laptop", "price": 1200},
#     {"name": "Phone", "price": 800}
# ]
# json.dump(data, file, ensure_ascii=False, indent=4)
# file.close()
# #--------------------------------------------------------------------------------------------------------
# file = open("C:/Users/TechLine/Desktop/Практика Py/json/JSON.json", "r")
# content = file.read()
# file.close()
# python_dict = json.loads(content)
# # print(python_dict) # [{'name': 'Laptop', 'price': 1200}, {'name': 'Phone', 'price': 800}]
# #--------------------------------------------------------------------------------------------------------
# for element in python_dict:
#     element["price"] += element["price"] * 10 / 100

# # print(python_dict) # [{'name': 'Laptop', 'price': 1320.0}, {'name': 'Phone', 'price': 880.0}]

# file = open("C:/Users/TechLine/Desktop/Практика Py/json/JSON.json", "w")
# data = python_dict
# from pprint import pprint
# pprint(data) # [{'name': 'Laptop', 'price': 1320.0}, {'name': 'Phone', 'price': 880.0}]
# json.dump(data, file, ensure_ascii=False, indent=4)
# file.close()
# # =======================================================================================================================================================




   
      

  