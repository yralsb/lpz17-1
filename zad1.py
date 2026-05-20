# 1. Прибавить 10 к каждому числу
result1 = list(map(lambda x: x + 10, [1, 2, 3, 4, 5]))
print(result1)  # [11, 12, 13, 14, 15]

# 2. Возвести в квадрат
result2 = list(map(lambda x: x ** 2, [3, 7, 2, 9, 4]))
print(result2)  # [9, 49, 4, 81, 16]

# 3. Преобразовать в верхний регистр
result3 = list(map(lambda x: x.upper(), ["a", "b", "c"]))
print(result3)  # ['A', 'B', 'C']

# 4. Добавить "Студент " перед именем
result4 = list(map(lambda x: "Студент " + x, ["Иван", "Анна", "Петр"]))
print(result4)  # ['Студент Иван', 'Студент Анна', 'Студент Петр']

# 5. Разделить на 2
result5 = list(map(lambda x: x / 2, [10, 20, 30, 40]))
print(result5)  # [5.0, 10.0, 15.0, 20.0]

kg_to_g = list(map(lambda x: x * 1000, [5, 12, 8, 3, 15]))
print(kg_to_g)  # [5000, 12000, 8000, 3000, 15000]