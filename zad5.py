# Способ 1: Обычный цикл
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
total = 0
for x in numbers:
    if x % 2 == 0:
        total += x ** 2
print(total)  # 220

# Способ 2: map + filter + reduce
from functools import reduce
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = reduce(lambda acc, x: acc + x,
                map(lambda x: x ** 2,
                    filter(lambda x: x % 2 == 0, numbers)))
print(result)  # 220

# Способ 3: Генератор списка + sum()
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = sum(x ** 2 for x in numbers if x % 2 == 0)
print(result)  # 220