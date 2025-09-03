# # Урок № 21 (16.08.2025)
# # Новая тема

# # Пример № 1
# import json

# # [
# #     {
# #         "model": "iPhone 13 pro",
# #         "brend": "Apple",
# #         "price": 1099,
# #         "quantity": 5
# #     },
# #     {
# #         "model": "iPhone 14 pro",
# #         "brend": "Apple",
# #         "price": 1199,
# #         "quantity": 2
# #     },
# #     {
# #         "model": "iPhone 15 pro",
# #         "brend": "Apple",
# #         "price": 1299,
# #         "quantity": 10
# #     }
# # ]
# # ============================================================================================
# # Специально для JSON файл готовые элементы

# def function_read():
#     with open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "r") as file:
#         data = json.load(file)    

#     for element in data:
#         print(element)   

# # ============================================================================================
# # Функция для чтения


# def function_creat():
#     with open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "r") as file:
#         data = json.load(file) 

#     creat_model = input("Введите модель: ")
#     creat_brend = input("Введите бренд: ")
#     creat_price = int(input("Введите цену: "))
#     creat_quantity = int(input("Введите количество: "))

#     new_dict = {
#         "model": creat_model,
#         "brend": creat_brend,
#         "price": creat_price,
#         "quantity": creat_quantity,
#     }

#     data.append(new_dict)

#     with open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "w") as file:
#         json.dump(data, file, ensure_ascii=False, indent=4)

#     print(f"Новый созданный элемент добавился {new_dict}")            


# # ============================================================================================
# # Функция для создания


# def function_update():
#     with open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "r") as file:
#         data = json.load(file)

#     models = []

#     for element in data:        
#         models.append(element["model"])
    
#     update_models = input(f"Укажите модель для изменения: {models}... ")  

#     for element in data:
#         if update_models == element["model"]: 

#             update_brend = input("Если хотите изменить бренд введите, а если хотите оставить без изменений то введите none: ") 
#             update_model = input("Если хотите изменить модель введите, а если хотите оставить без изменений то введите none: ")                                  
#             update_price = int(input("Если хотите изменить цену введите число, а если хотите оставить без изменений то введите 0: "))
#             update_quantity = int(input("Если хотите изменить количество введите число, а если хотите оставить без изменений то введите 0: "))    
          
#             if update_brend != "none":
#                 element["brend"] = update_brend

#             if update_model != "none":
#                 element["model"] = update_model

#             if update_price != 0:
#                 element["price"] = update_price

#             if update_quantity != 0:
#                 element["quantity"] = update_quantity

#             print(f"Данные успешно изменены {element}") 
#             break  
    
#     with open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "w") as file:
#         json.dump(data, file, ensure_ascii=False, indent=4)      
       
# # ============================================================================================
# # Функция для изменения


# def function_delete():
#     with open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "r") as file:
#         data = json.load(file) 

#     brends = []
#     models = []

#     for element in data:
#         brends.append(element["brend"])
#         models.append(element["model"])

#     delete_brend = input(f"Введите название бренда для удаления: {brends}... ")
#     delete_model = input(f"Введите название модели для удаления: {models}... ")  

#     for element in data:
#         if delete_brend == element["brend"] and  delete_model == element["model"]:
#             data.remove(element)

#     with open("C:/Users/TechLine/Desktop/Практика Py/folder_20_(JSON).json", "w") as file:
#         json.dump(data, file, ensure_ascii=False, indent=4)

#     print(f"Вы успешно удалили элемент {element}")            

# # ============================================================================================
# # Функция для удаления


# while True:
#     general = int(
#         input(
#             """    
#     1) Creat
#     2) Read
#     3) Update
#     4) Delete
#     5) Exit 
#     Выберите действия указав число пунктов: """
#         )
#     )

#     if general == 1:
#         function_creat()  # Функция для создания

#     elif general == 2:
#         function_read()  # Функция для чтения

#     elif general == 3:
#         function_update()  # Функция для изменения

#     elif general == 4:
#         function_delete()  # Функция для удаления

#     elif general == 5:
#         print("Вы вышли...")
#         break

#     else:
#         print("Попробуйте снова...")
