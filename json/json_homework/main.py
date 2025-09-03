# 3. Объединение данных из двух JSON-файлов
# Условие:
# Есть два файла:
# users.json — список пользователей с id и именами.
# scores.json — список с id и количеством баллов.
# Задача:
# Сделать новый JSON-файл result.json, где для каждого пользователя будет его имя и количество баллов.
#  Данные связывать по id.

# import json

# users_file = open("C:/Users/TechLine/Desktop/Практика Py/json/json_homework/users.json")
# users_content = users_file.read()
# users_list = json.loads(users_content)
# # print(users_list) # [{'id': 1, 'name': 'Hoji'}, {'id': 2, 'name': 'Abu'}]
# users_file.close()

# scores_file = open(
#     "C:/Users/TechLine/Desktop/Практика Py/json/json_homework/scores.json"
# )
# scores_content = scores_file.read()
# scores_list = json.loads(scores_content)
# # print(scores_list) # [{'id': 1, 'score': 100}, {'id': 2, 'score': 200}]
# scores_file.close()

# # zipped = zip(users_list, scores_list)
# # print(list(zipped))


# new_list = []
# for user in users_list:
#     for score in scores_list:
#         if user["id"] == score["id"]:          
#             res={"id": user["id"], "name": user["name"], "score": score["score"]}
#             new_list.append(res)

# # print(new_list) # [{'id': 1, 'name': 'Hoji', 'score': 100}, {'id': 2, 'name': 'Abu', 'score': 200}]

