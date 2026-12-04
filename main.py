
from read_from_file import read_data
from fight import calculate_hit

hero = read_data(r"data/heroes.txt")
villains = read_data(r"data/villains.txt")

hero_weapon = read_data(r"data/weapons.txt")
villain_weapon = read_data(r"data/weapons.txt")

hero_hit = calculate_hit(hero, hero_weapon)
villain_hit = calculate_hit(villains, villain_weapon)

print(f"{hero} uses {hero_weapon} and hits with power {hero_hit}")
print(f"{villains} uses {villain_weapon} and hits with power {villain_hit}")

if hero_hit > villain_hit:
    print(f"{hero} saves the day!")
elif hero_hit < villain_hit:
    print(f"{villains} and the dark side wins!")
else:
    print("It's a tie!)")