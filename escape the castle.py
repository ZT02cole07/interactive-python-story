print("Welcome to Escape the Castle!")

player_name  = input ("Enter Your Name ")
print("welcome " +  player_name)

player_age = input("Please Enter Your Age ")

player_weapon = input("What Weapon Would You Like " + player_name + "? (sword,bow,axe,shield,scythe)")

if player_weapon == "sword":
    print("You have chosen the sword.")
elif player_weapon == "bow":
    print("You have chosen the bow.")
elif player_weapon == "axe":
    print("You have chosen the axe.")
elif player_weapon == "shield":
    print("You have chosen the shield.")
elif player_weapon == "scythe":
    print("You have chosen the scythe.")
else:
    print("You have chosen an unknown weapon.")

print(f"Your journey begins now, {player_name}! You are armed with a {player_weapon} and ready to face the dangers ahead.")

# player stats

HP = 100
Stamina = 100
Gems = False

print(f"\n***PLAYER STATS***")
print(f"Name: {player_name}")
print(f"HP: {HP}")
print(f"Stamina: {Stamina}")
print(f"Gems: {Gems}")

# start of story

print(f"\n{player_name}, you find yourself in a dark cell.")
print ("You hear the sound of chains bashing together and thuds echoing down the hallway...")
print(f"\n Your story starts here")
