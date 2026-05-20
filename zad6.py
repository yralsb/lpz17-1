grades = [("Аня", [5,5,4,5]), ("Боря", [3,4,3,2]), ("Витя", [5,5,5,4]), ("Галя", [4,3,4,4])]
from functools import reduce

grades = [("Аня", [5,5,4,5]), ("Боря", [3,4,3,2]), ("Витя", [5,5,5,4]), ("Галя", [4,3,4,4])]

# Считаем средний балл каждого ученика
students_with_avg = list(map(lambda student: (student[0], sum(student[1]) / len(student[1])), grades))

# Отбираем отличников (средний ≥4.5)
excellent = list(filter(lambda x: x[1] >= 4.5, students_with_avg))

# Считаем средний балл класса
class_avg = reduce(lambda acc, x: acc + x[1], students_with_avg, 0) / len(students_with_avg)

print("Отличники:", excellent)
print("Средний балл класса:", round(class_avg, 2))