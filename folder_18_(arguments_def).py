# # Урок № 18 (Arguments def)
# tests = [
#     {
#         "question": "Сколько стран в мире?",
#         "answer": 194,
#         "varints": {
#             "a": 300,
#             "b": 150,
#             "c": 250,
#             "d": 194,
#         }
#     },
#     {
#         "question": "Столица Франции?",
#         "answer": "Париж",
#         "varints": {
#             "a": "Лондон",
#             "b": "Берлин",
#             "c": "Париж",
#             "d": "Рим",
#         }
#     },
#     {
#         "question": "Сколько континентов на Земле?",
#         "answer": 7,
#         "varints": {
#             "a": 5,
#             "b": 6,
#             "c": 7,
#             "d": 8,
#         }
#     },
#     {
#         "question": "Кто написал 'Войну и мир'?",
#         "answer": "Лев Толстой",
#         "varints": {
#             "a": "Фёдор Достоевский",
#             "b": "Александр Пушкин",
#             "c": "Лев Толстой",
#             "d": "Антон Чехов",
#         }
#     },
#     {
#         "question": "Какой элемент обозначается символом 'O' в таблице Менделеева?",
#         "answer": "Кислород",
#         "varints": {
#             "a": "Золото",
#             "b": "Кислород",
#             "c": "Серебро",
#             "d": "Азот",
#         }
#     }
# ]

# point = 0
# correct_count = 0
# input("Welcome To Test \n")


# def first_function(dic_t):
#     quest = f"{dic_t["question"]} \n"

#     for key, val in dic_t["varints"].items():
#         quest += f"\n {key}: {val}"

#     return quest


# def second_function(dic_t2, answers):

#     if dic_t2["varints"][answers] == dic_t2["answer"]:
#         print("правильно !")
#         return 3

#     else:
#         print("неправильно")
#         return 0


# for test in tests:

#     res = first_function(test)

#     users_answer = input(res + '\n')

#     res2 = second_function(test, users_answer)
#     point += res2


# print("Ваш общий балл: ", point, correct_count)


# Задание 1: Сумма всех чисел
# Описание:
# Напиши функцию sum_all(*args), которая принимает любое количество чисел и возвращает их сумму.
# Но! Если передан ещё параметр multiplier через **kwargs, то сначала суммируем числа, а потом умножаем на этот множитель.

# Пример:

# print(sum_all(1, 2, 3))                 # 6
# print(sum_all(1, 2, 3, multiplier=2))   # 12


# def example(*args, **kwargs):
#     total = 0

#     for value_args in args:
#         total += value_args

#     for key, value_kwargs in kwargs.items():
#         print(total * value_kwargs )



# example(1, 2, 3, multiplier=2)


# Дом работа 
# Задание № 1 ----------------------------------------------------------------------------------
# Задание 1: Фильтр по ключам
# Описание:
# Напиши функцию filter_dict(data, *keys) — она принимает словарь data и любое количество ключей через *args,
# и возвращает новый словарь, в котором останутся только указанные ключи.

# Пример:
# data = {"name": "Hoji", "age": 25, "city": "Bishkek"}
# print(filter_dict(data, "name", "city"))  
# {'name': 'Hoji', 'city': 'Bishkek'}

# data1 = {"name": "Hoji", "age": 25, "city": "Bishkek"}

# def filter_dict(data, *keys):
   
#     new_data = {}         

#     for key2 in keys:            

#         if key2 in data:
#             new_data[key2] = data[key2] 

#     print(new_data)   

# filter_dict(data1, "name", "age")





# # Задание № 2 ----------------------------------------------------------------------------------
# # Использовать функцию в CRUD

# admins = [
#     {
#         "name": "Hoji",
#         "id": 1,
#         "email": "hadzhi@gmail.com",
#         "password": "something",
#         "is_admin": True,
#     },
# ]


# # ==============================================================================================================================
# def read_functon(elements_in_admins):
#     for elements in elements_in_admins:
#         print(elements)
# # Функция для чтения и просто показвает элементы внутри admins



    

# # ==============================================================================================================================
# def creat_function(name, id, email, password, admin):
#     new_dict = {}
#     new_dict["name"] = name
#     new_dict["id"] = id
#     new_dict["email"] = email 
#     new_dict["password"] = password
#     new_dict["is_admin"] = admin
#     admins.append(new_dict)
# # Функция для создания 




# # ==============================================================================================================================
# def update_function(id):
#     for upd_user in admins:
#         if upd_user["id"] == id:
#             choose_update = input("""
# Введите ключ (name, id, email, password, is_admin): """)
                                
#             if choose_update in upd_user:
#                 new_value = input("Введите новое значение: ")
#                 upd_user[choose_update] = new_value
#                 print("Изменение прошло успешно! ")
# # Функция для изменения





# # ==============================================================================================================================
# def delete_function(id):
#     for del_user in admins:
#         if del_user["id"] == id:
#             admins.remove(del_user)
#             print(f"""
# Вы удалили пользователя у которого айди: {id}
# Инвормация удаленного пользователя
# {del_user} """)             
#             break
# # Функция для удаления 





# # ==============================================================================================================================
# def login_logout_function(email, password):

#     for find_person in admins:
            
#         if find_person["email"] == email and find_person["password"] == password and find_person["is_admin"] == False:

#             while True:
#                 users = input("""
# 1) Посмотреть список пользователей
# 2) ВЫход из системы 
# """)
#                 if int(users) == 1: # ----------------------------------------------------------
#                     read_functon(admins) # Функция для чтения и просто показвает элементы внутри admins вызвана в первый раз
                    

#                 elif int(users) == 2: # ---------------------------------------------------------- 
#                     print("Вы вышли... ")
#                     break  

#                 else:
#                     print("Попробуйте снова... ")

#         elif find_person["email"] == email and find_person["password"] == password and find_person["is_admin"] == True:

#             while True:

#                 admins2 = input("""
# 1) Посмотреть список пользователей
# 2) Добавить пользователя
# 3) Изменить пользователя
# 4) Удалить пользователя 
# 5) Выход из системы
# """)
#                 if int(admins2) == 1: # ----------------------------------------------------------
#                     read_functon(admins) # Функция для чтения и просто показвает элементы внутри admins вызвана во воторой раз
                    
#                 elif int(admins2) == 2: # ----------------------------------------------------------
#                     creat_name = input("Введите имя: ")
#                     creat_id = int(input("Введите id: "))
#                     creat_email = input("Введите логин email: ")
#                     creat_password = input("Введите пароль: ")
#                     creat_is_admin = input("Укажите Админ? True/False  ").lower() == "true"

#                     creat_function(creat_name, creat_id, creat_email, creat_password, creat_is_admin) # Вызываю функцию для создания вызывается во второй раз

#                 elif int(admins2) == 3: # ----------------------------------------------------------]

#                     update_users = int(input("""
# Укажите номер айди для изменения пользователя
# """))
#                     update_function(update_users) # Вызываю функцию для изменения вызывается в первый раз 
                    
#                 elif int(admins2) == 4: # ----------------------------------------------------------
#                         delete_users = int(input("""
# Укажите номер айди для удаления пользователя
# """))
#                         delete_function(delete_users) # Вызываю функцию для удаления вызывается в первый раз     
                        

#                 elif int(admins2) == 5: # ----------------------------------------------------------
#                     print("Вы вышли... ")
#                     break

#                 else: # ----------------------------------------------------------
#                     print("Попробуйте снова... ")
# # Функция для входа как логин и пароль




# while True: # ==============================================================================================================================
#     user = input(
#         """
# Добро пожаловать в систему
# упарвления пользователями
# 1) Register
# 2) Login
# 3) Exit
# """
#     )

#     if int(user) == 1: # ----------------------------------------------------------
#         creat_name = input("Введите имя: ")
#         creat_id = int(input("Введите id: "))
#         creat_email = input("Введите логин email: ")
#         creat_password = input("Введите пароль: ")
#         creat_is_admin = input("Укажите Админ? True/False  ").lower() == "true"       
            
#         creat_function(creat_name, creat_id, creat_email, creat_password, creat_is_admin) # Вызываю функцию для создания вызывается первый раз    

#     elif int(user) == 2: # ----------------------------------------------------------
#         go_email = input("Введите логин email: ")
#         go_password = input("Введите пароль: ")

#         login_logout_function(go_email, go_password) # Функция для входа как логин и пароль вызывается первый раз  
     
#     elif int(user) == 3: # ----------------------------------------------------------
#         print("Вы вышли... ")
#         break

#     else: # ----------------------------------------------------------
#         print("Попробуйте снова... ")
# # Основной цикл