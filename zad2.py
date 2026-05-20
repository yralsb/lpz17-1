# 1. Только числа, кратные 5
res1 = list(filter(lambda x: x % 5 == 0, [10, 15, 20, 25, 30]))
print(res1)  # [10, 15, 20, 25, 30]

# 2. Только слова длиннее 3 букв
res2 = list(filter(lambda x: len(x) > 3, ["кот", "собака", "ёж", "слон"]))
print(res2)  # ['собака', 'слон']

# 3. Только положительные числа
res3 = list(filter(lambda x: x > 0, [-5, 3, -2, 0, 7, -1, 8]))
print(res3)  # [3, 7, 8]

# 4. Только имена на букву "А"
res4 = list(filter(lambda x: x.startswith("А"), ["Анна", "Борис", "Алексей", "Виктор"]))
print(res4)  # ['Анна', 'Алексей']

# 5. Только числа больше 18
res5 = list(filter(lambda x: x > 18, [21, 18, 25, 16, 19, 30]))
print(res5)  # [21, 25, 19, 30]

candidates = [175, 182, 190, 168, 185]
selected = list(filter(lambda h: h >= 180, candidates))
print(selected)  # [182, 190, 185]