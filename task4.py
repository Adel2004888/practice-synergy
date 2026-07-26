N = int(input("Введите общее количество голов: "))

power = 1

while N > 4:
    power *= 3
    N -= 3

power *= N

print("Максимальная сила стаи:", power)
