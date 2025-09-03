# Урок № 9
# Методы List()

# Пример № 1 (добваить элемент на 2-о1 индекс)
# arr = ["b", "c", "5", "23", "43", "d"]
# arr.insert(2, "Backend")
# print(arr)


# Пример № 2 remove удалить четные
# arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# for i in arr:
#     if i % 2 == 0:
#         arr.remove(i)

# print(arr)


# Пример № 3 Вставить 0 перед каждым отрицательным числом (for)
# arr = [3, -2, 4, -1]
# arr2 = list()

# for i in range(len(arr)):
#     if arr[i] < 0:
#         arr2.append(i)

# for k in range(len(arr)):
#     for j in arr2:
#         if arr[k] < 0:
#             if k == j:
#                 arr.insert(i, 0)

# print(arr)


# другое решение
# arr = [1, -2, 3, -4, 5, -6]
# result_arr = list()
# zero_num = 0

# for i in arr:

#     if i < 0:
#         result_arr.append(zero_num)

#     result_arr.append(i)

# print(result_arr)


# Дом работа ________________________________________________________________________________
# Задание 1— Сделай очередь
# Есть пустой список queue = [].
# Добавить три человека в очередь (append).
# Вставить ещё одного человека во второе место (insert).
# Убрать первого человека из очереди (pop(0)).
# Вывести, кто ушёл, и кто остался.


# queue = []
# print(f"Пустой список: {queue}")
# print()

# human_first = "Василий первый"
# human_second = "Петр второй"
# human_third = "Савелий третий"

# queue.append(human_first)
# queue.append(human_second)
# queue.append( human_third)
# print(f"Добавили троих: {queue}")
# print()

# human_insert = "АЛЕКСАНДР"
# queue.insert(1, human_insert)
# print(f"Добавили на второе место согласно по условиям задачи: {queue}")
# print()

# human_delete = queue.pop(0)
# print(f"Убрали элемента у которого индекс 0 согласно по условиям задачи: {queue}")
# print()

# print(f"в результате ушел: {human_delete} \nи остался: {human_insert}")


# Задание 2 —  Удалить все одинаковые элементы___________________________________
# напишите цикл, который удаляет все дубликаты из списка.
# (Потому что remove убирает только первую!)

# from random import randint
# arr = list()

# for i in range(15):
#     a = randint(1, 10)
#     arr.append(a)
# print(f"Случайный массив на 15 чисел в диапазоне (от 1 до 10): \n{arr}")
# print()

# arr_result = list()
# for i in arr:
#     if i not in arr_result:
#         arr_result.append(i)

# print(f"Дубликаты удалены и результат: {arr_result}")


# Задание 3______________________________________
# number_inside_matrix = int(
#     input("Введите число для заполнения внутренний части матрицы: ")
# )
# number_outside_matrix = int(
#     input("Введите число для заполнения внешней части периметра матрицы: ")
# )
# size_height = int(
#     input(
#         "Введите число который будет указыать размер количества элементов по высоте: "
#     )
# )
# size_width = int(
#     input(
#         "Введите число который будет указыать размер количества элементов по ширине: "
#     )
# )
# arr_example = list()

# for i in range(size_height):
#     new_arr = list()
#     for j in range(size_width):
#         if i == 0 or i == size_height - 1 or j == 0 or j == size_height - 1:
#             new_arr.append(number_outside_matrix)
#         else:
#             new_arr.append(number_inside_matrix)
#     arr_example.append(new_arr)

# for new_arr in arr_example:
#     print(*new_arr)


# # Задание 4______________________________________
# number_general_line = int(
#     input("Введите число для  заполнения главной диоганали матрицы: ")
# )
# number_under_matrix = int(input("Введите число для заполнения нижней части матрицы: "))
# number_up_matrix = int(input("Введите число для заполнения вверхней части матрицы: "))

# size = int(
#     input(
#         "Введите число который будет указыать размер количества элементов по высоте и по ширине: "
#     )
# )

# for i in range(size):
#     for j in range(size):
#         if i == j:
#             print(number_general_line, end=" ")
#         elif i > j:
#             print(number_under_matrix, end=" ")
#         else:
#             print(number_up_matrix, end=" ")
#     print()


# # Задание 4______________________________________ (Обратная версия)
# number_general_line = int(input("Введите число для для заполнения главной диоганали: "))
# number_under_matrix = int(
#     input("Введите число для для заполнения нижней части матрицы: ")
# )
# number_up_matrix = int(
#     input("Введите число для для заполнения вверхней части матрицы: ")
# )

# size = 10
# for left in range(size):
#     for right in range(size):
#         if left + right == size - 1:
#             print(number_general_line, end=" ")
#         elif left >= size - right: 
#             print(number_up_matrix, end=" ")
#         else:
#             print(number_under_matrix, end=" ")
#     print()



