# # Урок № 14 (31.07.2025)
# # Методы словаря
# # CRUD
# #
# # Пример № 1

# telephones = [
#     {
#         "model": "iPhone 13 pro",
#         "brend": "Apple",
#         "price": 1099,
#         "quantity": 5,
#     },
#     {
#         "model": "iPhone 14 pro",
#         "brend": "Apple",
#         "price": 1199,
#         "quantity": 2,
#     },
#     {
#         "model": "iPhone 15 pro",
#         "brend": "Apple",
#         "price": 1299,
#         "quantity": 10,
#     },
# ]

# lis = ""
# for phone in telephones:
#             lis += f"\n {telephones.index(phone) + 1})"

#             for key, value in phone.items():
#                 lis += f" {key}: {value} \n"

# while True:    

#     user = input("""    
#     1) Creat
#     2) Read
#     3) Update
#     4) Delete
#     5) Exit 
#     Выберите действия указав число: """)

#     # ---------------------------------------------------------------------------
#     if int(user) == 1: 
#         creat_model = input("Введите модель: ")
#         creat_brend = input("Введите бренд: ") 
#         creat_price = input("Введите цену: ")
#         creat_quantity = input("Введите количество: ")

#         new_dict = {}
#         new_dict["model"] = creat_model
#         new_dict["brend"] = creat_brend
#         new_dict["price"] = creat_price
#         new_dict["quantity"] = creat_quantity

#         telephones.append(new_dict)

#     # ---------------------------------------------------------------------------
#     elif int(user) == 2:      
       
              
#         print(lis)        

#     # ---------------------------------------------------------------------------
#     elif user == "3":
#         update_choose = input(f"""
#     {lis}
#     Выберите элемент для изменения данных указав по номеру: """)
        
#         for keys in range(len(telephones)):
#             if update_choose == f"{keys + 1}":              

#                 update_choose1 = input(f"""
#     {telephones[keys]}                                       
#     Напишите что именно хотите изменить: """)
#                 for j in telephones[keys]:
#                     aa = telephones[keys]
#                     if update_choose1 == f"{j}":
#                         value_j = input("введите изменение ")
#                         aa[j] = value_j
                        

#         lis = ""              

#         for phone in telephones:
#             lis += f"\n {telephones.index(phone) + 1})"

#             for key, value in phone.items():
#                 lis += f" {key}: {value} \n"             

  

#     # ---------------------------------------------------------------------------
#     elif int(user) == 4:
#         delete_choose = input(f"""
#     {lis}
#     Выберите элемент для удаления указав номер: """)    
        
#         for keys in range(len(telephones)):  
#             if delete_choose == f"{keys + 1}":
#                 delete_element = telephones.pop(keys)
#                 print(f"""
#     Вы удалили элемент по номеру: {delete_choose}
#     Удаленный элемент: {delete_element} """)
                
#         lis = ""

#         for phone in telephones:
#             lis += f"\n {telephones.index(phone) + 1})"

#             for key, value in phone.items():
#                 lis += f" {key}: {value} \n"                        
         
         
#     # ---------------------------------------------------------------------------
#     elif int(user) == 5:
#         print("Вы вышли... ")
#         break



#     # ---------------------------------------------------------------------------
#     else:
#         print("У нас нету других функций, попробуйте снова... ")
