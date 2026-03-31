from character import Hero, Villain
from file_utils import get_random_from_file


hero_name = get_random_from_file(r"data\heroes.txt")
hero_weapon = get_random_from_file(r"data\weapons.txt")
villian_name = get_random_from_file(r"data\villains.txt")
villian_weapon = get_random_from_file(r"data\weapons.txt")

hero = Hero(hero_name, hero_weapon)
villian = Villain(villian_name, villian_weapon)


print("=== BATTLE STARTS ===")

print(f"Hero: {hero.name} | HP: {hero.hp} | Weapon: {hero.weapon}")
print(f"Villain: {villian.name} | HP: {villian.hp} | Weapon: {villian.weapon}")

round_number = 1

while hero.is_alive() and villian.is_alive():
    print(f"--- ROUND {round_number} ---")
    
    hero.attack(villian)

    if not villian.is_alive():
        break

    villian.attack(hero)

    round_number = round_number + 1

print("=== BATTLE ENDS ===")

if hero.is_alive():
    print(f"{hero.name} saves the day!")
else:
    print(f"The darkside wins!")



