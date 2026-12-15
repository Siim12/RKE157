
import random

def read_file(filename):
    with open(filename, "r") as file:
        return file.read().splitlines()


def calculate_attack(weapon):
    return 10 + random.randint(0, len(weapon))


heroes = read_file("heroes.txt")
villains = read_file("villains.txt")
weapons = read_file("weapons.txt")

hero = random.choice(heroes)
villain = random.choice(villains)

hero_weapon = random.choice(weapons)
weapons.remove(hero_weapon)
villain_weapon = random.choice(weapons)

hero_health = 100
villain_health = 100

print("Welcome to Epic Fight!")
print(hero, "has", hero_weapon)
print(villain, "has", villain_weapon)
print()

while hero_health > 0 and villain_health > 0:

    hero_damage = calculate_attack(hero_weapon)
    villain_health = max(0, villain_health - hero_damage)

    print(hero, "attacks with", hero_weapon)
    print("Damage:", hero_damage)
    print(villain, "health:", villain_health)
    print()

    if villain_health == 0:
        break

    villain_damage = calculate_attack(villain_weapon)
    hero_health = max(0, hero_health - villain_damage)

    print(villain, "attacks with", villain_weapon)
    print("Damage:", villain_damage)
    print(hero, "health:", hero_health)
    print()

if hero_health > 0:
    print(hero, "wins!")
else:
    print(villain, "wins!")
