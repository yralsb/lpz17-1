# 1. Четные → умножить на 10
res1 = list(map(lambda x: x * 10, filter(lambda x: x % 2 == 0, [3, 8, 5, 12, 7, 15])))
print(res1)  # [80, 120]

# 2. Нечетные → возвести в квадрат
res2 = list(map(lambda x: x ** 2, filter(lambda x: x % 2 != 0, [1, 2, 3, 4, 5, 6, 7, 8, 9])))
print(res2)  # [1, 9, 25, 49, 81]

# 3. Кратные 5 → разделить на 5
res3 = list(map(lambda x: x // 5, filter(lambda x: x % 5 == 0, [10, 25, 30, 45, 50, 65])))
print(res3)  # [2, 5, 6, 9, 10, 13]

# 4. Начинающиеся на гласную → добавить "сладкий "
res4 = list(map(lambda x: "сладкий " + x,
                filter(lambda x: x[0] in "аеёиоуыэюя", ["яблоко", "груша", "арбуз", "дыня"])))
print(res4)  # ['сладкий яблоко', 'сладкий арбуз']

# 5. Больше 200 → уменьшить на 50
res5 = list(map(lambda x: x - 50, filter(lambda x: x > 200, [100, 150, 200, 250, 300])))
print(res5)  # [200, 250]

prices = [500, 1200, 800, 1500, 2000]
discounted = list(map(lambda p: p * 0.9, filter(lambda p: p > 1000, prices)))
print(discounted)  # [1080.0, 1350.0, 1800.0]