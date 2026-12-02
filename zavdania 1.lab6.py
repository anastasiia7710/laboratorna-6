point = (3, -7, 12)
print("Кортеж координат:", point)
print("Кількість елементів:", len(point))
print("x =", point[0])
print("y =", point[1])
print("z =", point[2])
print("Останній елемент (індекс -1):", point[-1])
print("Зріз point[0:2] (x, y):", point[0:2])
print("Зріз point[1:] (y, z):", point[1:])
value = -7
if value in point:
    print(f"Значення {value} є у кортежі")
else:
    print(f"Значення {value} відсутнє у кортежі")

print("Чи є 100 у кортежі?", 100 in point)
print("Перебір елементів:")
for coord in point:
    print(coord)
axes = ("x", "y", "z")
for axis, coord in zip(axes, point):
    print(f"{axis} = {coord}")
x, y, z = point
print("Розпаковані координати:")
print("x =", x)
print("y =", y)
print("z =", z)
