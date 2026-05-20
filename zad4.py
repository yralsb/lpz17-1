from functools import reduce

# 1. Произведение
numbers = [2, 3, 4, 5]
result = reduce(lambda a, b: a * b, numbers)
print(result)  # 120
# Шаги: a=2,b=3→6; a=6,b=4→24; a=24,b=5→120

# 2. Максимальное число
numbers = [7, 3, 9, 2]
result = reduce(lambda a, b: a if a > b else b, numbers)
print(result)  # 9
# Шаги: a=7,b=3→7; a=7,b=9→9; a=9,b=2→9

# 3. Сумма
numbers = [10, 20, 30, 40, 50]
result = reduce(lambda a, b: a + b, numbers)
print(result)  # 150
# Шаги: 10+20=30; 30+30=60; 60+40=100; 100+50=150

# 4. Объединить в строку
words = ["Я", "люблю", "Python"]
result = reduce(lambda a, b: a + " " + b, words)
print(result)  # "Я люблю Python"
# Шаги: "Я люблю"; "Я люблю Python"

# 5. Наибольший общий делитель (через алгоритм Евклида)
def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)
numbers = [5, 10, 15, 20]
result = reduce(gcd, numbers)
print(result)  # 5


factorial_5 = reduce(lambda a, b: a * b, range(1, 6))
print(factorial_5)  # 120
# range(1,6) = [1,2,3,4,5]; произведение = 120