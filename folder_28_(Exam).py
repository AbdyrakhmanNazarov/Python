# Урок № 28 (02.09.2025)
# Exam

# 1. Анаграммы

# Напиши функцию is_anagram(word1, word2), которая проверяет, являются ли два слова анаграммами.
# Пример:
# is_anagram("listen", "silent") → True
# is_anagram("hello", "world") → False

# def is_anagram(word1, word2):
#     return sorted(word1) == sorted(word2)

# print(is_anagram("listen", "silent"))  # True
# print(is_anagram("hello", "world"))    # False
#=================================================================================================


# 2. Магический квадрат

# Проверь, является ли двумерный список (матрица) магическим квадратом.
# Магический квадрат — это матрица, где суммы чисел по строкам, столбцам и диагоналям равны.

# Пример:
# [
#   [2, 7, 6],
#   [9, 5, 1],
#   [4, 3, 8]
# ]
# → True

# def is_magic_square(matrix):
#     n = len(matrix)

#     magic_sum = sum(matrix[0])

#     for row in matrix:
#         if sum(row) != magic_sum:
#             return False

#     for col in range(n):
#         if sum(matrix[row][col] for row in range(n)) != magic_sum:
#             return False

#     if sum(matrix[i][i] for i in range(n)) != magic_sum:
#         return False

#     if sum(matrix[i][n - 1 - i] for i in range(n)) != magic_sum:
#         return False

#     return True

# matrix1 = [
#     [2, 7, 6],
#     [9, 5, 1],
#     [4, 3, 8]
# ]

# matrix2 = [
#     [1, 2],
#     [3, 4]
# ]

# print(is_magic_square(matrix1))  # True
# print(is_magic_square(matrix2))  # False

#=================================================================================================


# 3. Файл и статистика

# Создай текстовый файл data.txt, запиши в него несколько строк.
# Напиши функцию, которая считает:

# количество строк

# количество слов

# количество уникальных слов
# def analyze_file(filename):
#     with open(filename, "r", encoding="utf-8") as f:
#         lines = f.readlines()  

#     num_lines = len(lines)

#     words = []
#     for line in lines:
#         words.extend(line.strip().split())

#     num_words = len(words)
#     unique_words = len(set(words))

#     return num_lines, num_words, unique_words


# with open("data.txt", "w", encoding="utf-8") as f:
#     f.write("Hello world\n")
#     f.write("Python is great\n")
#     f.write("Hello Python\n")

# lines, words, unique = analyze_file("data.txt")
# print("Количество строк:", lines)
# print("Количество слов:", words)
# print("Количество уникальных слов:", unique)
#=================================================================================================



# 4. Числа и разложение


# Напиши функцию prime_factors(n), которая принимает число n и возвращает список его простых множителей.
# Пример:
# prime_factors(84) → [2, 2, 3, 7]

def prime_factors(n):
    factors = []
    divisor = 2
    while n > 1:
        while n % divisor == 0:  
            factors.append(divisor)
            n //= divisor
        divisor += 1
    return factors


print(prime_factors(84))   
print(prime_factors(100))  
#=================================================================================================


# 5. Рекурсия: Ханойская башня

# Напиши рекурсивную функцию hanoi(n, source, target, auxiliary), которая выводит шаги решения задачи о Ханойских башнях.

# Пример (n=3):
# Переместить диск 1 со стержня A на стержень C
# Переместить диск 2 со стержня A на стержень B
# ...

# def hanoi(n, source, target, auxiliary):
#     if n == 1:
#         print(f"Переместить диск 1 со стержня {source} на стержень {target}")
#         return

#     hanoi(n - 1, source, auxiliary, target)
  
#     print(f"Переместить диск {n} со стержня {source} на стержень {target}")
  
#     hanoi(n - 1, auxiliary, target, source)

# hanoi(3, "A", "C", "B")
#=================================================================================================