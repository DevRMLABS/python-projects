# SKYRIM: THE DRAGONBORN'S JOURNEY

print("=======================================")
print("         THE ELDER SCROLLS V      ")
print("          THE DRAGON BORN         ")
print("=======================================")

# Character creation

name = input("enter your character's name: ")

race = input("enter your character's race: ")
if race == "Nord":
    print("You are a child to the cold slopes of skyrim.")
elif race == "Imperial":
    print("You are loyal to the empire and serve General Tullius")
elif race == "Khajiit":
    print("You are a Khajiit! a feline warrior known for agility and stealth")
if race == "High elf":
    print("You are a child with a natural aptitude to magic.")

# Starting attributes

health = 100
gold = 50
is_alive = True
enemy_health = 50

# Character information

print("/n===== CHARACTER SHEET =====")

print("Name:", name)
print("Race:", race)
print("Health:", health)
print("Gold:", gold)
print("Alive:", is_alive)

print(
    "You discover a lone Orc warrior who wishes for one final dual with a worthy opponent"
)

choice = input("Do you want to fight or flee?")
if choice == "fight":
    print("You draw your primary weapon and prepare to fight")

    print("The battle has begins!")
    while health > 0 and enemy_health > 0:
        enemy_health -= 10
        print("Orc remaining health:", enemy_health)

        if enemy_health <= 0:
            print("The Orc has been defeated")
            break


        print(
            "The Orc screams in a frenzy, he hit's you with his mace dealing you 15 damage"
        )
        health -= 15
        print("Your remaining health:", health)
elif choice == "flee":
    print("You decide to not take your chances and flee to the hilltop.")
else:
    print("Invalid choice, the lone Orc awaits your decision")

def calculate_damage(player_attack, enemy_defence):
       damage = max(0, player_attack - enemy_defence)
       return damage
print(calculate_damage(45, 15))
print(calculate_damage(60, 20))
print(calculate_damage(22, 25))
print(calculate_damage(43, 18))
print(calculate_damage(32, 21))
print(calculate_damage(65, 24))
print(calculate_damage(73, 12))
print(calculate_damage(45, 19))


