# Урок № 20 (14.08.2025)
# Новая тема (JSON)
# Задача 1
# Сохранить словарь с информацией о 3-х студентах в JSON-файл, затем прочитать и вывести только их имена.
# import json
# file = open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "w")

# data = {
#     "student": [
#         {"name": "Abu", "age": 32, "from": "Osh"},
#         {"name": "Ali", "age": 28, "from": "Bishkek"},
#         {"name": "Amir", "age": 25, "from": "Naryn"}
#     ]
# }

# json.dump(data, file, ensure_ascii=False, indent=4)
# file.close()


# file = open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "r")
# content = file.read()
# file.close()


# python_dict = json.loads(content)
# # print(python_dict) # {'student': [{'name': 'Abu', 'age': 32, 'from': 'Osh'}, {'name': 'Ali', 'age': 28, 'from': 'Bishkek'}, {'name': 'Amir', 'age': 25, 'from': 'Naryn'}]}
# # print(python_dict["student"]) # [{'name': 'Abu', 'age': 32, 'from': 'Osh'}, {'name': 'Ali', 'age': 28, 'from': 'Bishkek'}, {'name': 'Amir', 'age': 25, 'from': 'Naryn'}]

# for elements in python_dict["student"]:
#     # print(elements) # {'name': 'Abu', 'age': 32, 'from': 'Osh'} {'name': 'Ali', 'age': 28, 'from': 'Bishkek'} {'name': 'Amir', 'age': 25, 'from': 'Naryn'}
#     print(elements["name"]) # Abu Ali Amir

# =====================================================================================================================================================================================


