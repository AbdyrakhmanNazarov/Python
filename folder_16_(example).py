# # # # Дом работа
# admins = [
#     {
#         "name": "Hoji",
#         "id": 1,
#         "email": "hadzhi@gmail.com",
#         "password": "something",
#         "is_admin": True,
#     },
# ]

# while True:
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

#         new_dict = {}
#         new_dict["name"] = creat_name
#         new_dict["id"] = creat_id
#         new_dict["email"] = creat_email
#         new_dict["password"] = creat_password
#         new_dict["is_admin"] = creat_is_admin

#         admins.append(new_dict)

#     elif int(user) == 2: # ----------------------------------------------------------
#         go_email = input("Введите логин email: ")
#         go_password = input("Введите пароль: ")

#         for find_person in admins:
            
#             if find_person["email"] == go_email and find_person["password"] == go_password and find_person["is_admin"] == False:

#                 while True:
#                     users = input("""
# 1) Посмотреть список пользователей
# 2) ВЫход из системы 
# """)
#                     if int(users) == 1: # ----------------------------------------------------------
#                         print(admins)

#                     elif int(users) == 2: # ---------------------------------------------------------- 
#                         print("Вы вышли... ")
#                         break  

#                     else:
#                         print("Попробуйте снова... ")

#             elif find_person["email"] == go_email and find_person["password"] == go_password and find_person["is_admin"] == True:

#                 while True:

#                     admins2 = input("""
# 1) Посмотреть список пользователей
# 2) Добавить пользователя
# 3) Изменить пользователя
# 4) Удалить пользователя 
# 5) Выход из системы
# """)
#                     if int(admins2) == 1: # ----------------------------------------------------------
#                         for elements in admins:
#                             print(elements)
                    
#                     elif int(admins2) == 2: # ----------------------------------------------------------
#                         creat_name = input("Введите имя: ")
#                         creat_id = int(input("Введите id: "))
#                         creat_email = input("Введите логин email: ")
#                         creat_password = input("Введите пароль: ")
#                         creat_is_admin = input("Укажите Админ? True/False  ").lower() == "true"

#                         new_dict = {}
#                         new_dict["name"] = creat_name
#                         new_dict["id"] = creat_id
#                         new_dict["email"] = creat_email
#                         new_dict["password"] = creat_password
#                         new_dict["is_admin"] = creat_is_admin

#                         admins.append(new_dict)

#                     elif int(admins2) == 3: # ----------------------------------------------------------
#                         update_users = int(input("""
# Укажите номер айди для изменения пользователя
# """))
#                         for upd_user in admins:
#                             if upd_user["id"] == update_users:
#                                 choose_update = input("""
# Введите ключ (name, id, email, password, is_admin): """)
                                
#                                 if choose_update in upd_user:
#                                     new_value = input("Введите новое значение: ")
#                                     upd_user[choose_update] = new_value
#                                     print("Изменение прошло успешно! ")


#                     elif int(admins2) == 4: # ----------------------------------------------------------
#                         delete_users = int(input("""
# Укажите номер айди для удаления пользователя
# """))
#                         for del_user in admins:
#                             if del_user["id"] == delete_users:
#                                 admins.remove(del_user)
#                                 print(f"""
# Вы удалили пользователя у которого айди: {delete_users}
# Инвормация удаленного пользователя
# {del_user} """)             
#                                 break

#                     elif int(admins2) == 5: # ----------------------------------------------------------
#                         print("Вы вышли... ")
#                         break

#                     else: # ----------------------------------------------------------
#                         print("Попробуйте снова... ")


#     elif int(user) == 3: # ----------------------------------------------------------
#         print("Вы вышли... ")
#         break

#     else: # ----------------------------------------------------------
#         print("Попробуйте снова... ")
