from Animal import Animal
from Bird import Bird
from Parrot import Parrot
from Fish import Fish
from Snake import Snake
from mmn14 import (
    average_calories,
    how_many_talking_parrots,
    how_many_animal_type,
    top_calories,
    only_unique_animals
)

print("===== STARTING MAMAN 14 TESTER =====\n")

# === Create sample animals ===
a1 = Animal("brown", 200)
b1 = Bird("yellow", 300, True)
b2 = Bird("gray", 500, False)
p1 = Parrot("green", 250, True, True)
p2 = Parrot("red", 260, False, False)
f1 = Fish("blue", 400, "salted")
f2 = Fish("orange", 350, "sweet")
s1 = Snake("black", 800, 20.0, True)
s2 = Snake("white", 900, 8.0, False)

animals = [a1, b1, b2, p1, p2, f1, f2, s1, s2]

# === Test __str__ outputs ===
print("=== Testing __str__ representations ===")
for a in animals:
    print(a)
print()

# === Test daily_calories ===
print("=== Testing daily_calories ===")
for a in animals:
    print(f"{a.__class__.__name__}: {a.daily_calories()} calories")
print()

# === Test equality (__eq__) ===
print("=== Testing equality (__eq__) ===")
print("p1 == p2:", p1 == p2)
print("b1 == Bird('yellow', 300, True):", b1 == Bird("yellow", 300, True))
print()

# === Test average_calories ===
print("=== Testing average_calories() ===")
avg = average_calories(animals)
print("Average daily calories:", avg)
print()

# === Test how_many_talking_parrots ===
print("=== Testing how_many_talking_parrots() ===")
talking = how_many_talking_parrots(animals)
print("Talking parrots:", talking)
print()

# === Test how_many_animal_type ===
print("=== Testing how_many_animal_type() ===")
counts = how_many_animal_type(animals)
print(counts)
print()

# === Test top_calories ===
print("=== Testing top_calories() ===")
top = top_calories(animals)
print("Animal with top calories:", top)
print()

# === Test only_unique_animals ===
print("=== Testing only_unique_animals() ===")
unique = only_unique_animals(animals)
if unique:
    for u in unique:
        print(u)
else:
    print("None")
print()

print("===== TESTER FINISHED SUCCESSFULLY =====")
