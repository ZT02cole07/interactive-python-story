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
inventory = []


print(f"\n***PLAYER STATS***")
print(f"Name: {player_name}")
print(f"HP: {HP}")
print(f"Stamina: {Stamina}")
print(f"Gems: {Gems}")

# start of story

print(f"\n{player_name}, you find yourself in a dark cell.")
print ("You hear the sound of chains bashing together and thuds echoing down the hallway...")
print(f"\n Your story starts here")

print("You have awoke in a dark cell")

has_item = False

while has_item == False:
    choice=input("\nWould you like to investigate the door,window or bed?").lower()

    if choice=="door":
      print("you walk up to the door and look through the bars but see no way out")

    elif choice=="window":
     print(f"{player_name}has chosen to check out the window")
     print("you can see smoke from afar but there isnt a way out")

    elif choice=="bed":
     print("you search under the bed and find a pin")
     inventory.append ("pin")
     has_item = True
     print("TIP use this to picklock a door")
    else:
     print("you have chosen to not investigate anything")

print (f"\nyou picklock the cell door and are meeted with a dark gloomy hallway")
print(" You walk down the hallway and see a open cell with a box")
choose=input("Would You Like To Open The Box?" "( yes or no)").lower()
if choose == "yes":
    print("You have found armour!")
    inventory.append('armour')

else:
    print("you have chosen to leave the box alone")

print(f"\nYour inventory:{inventory}")

if "armour"in inventory:
    print("You have equipped armour")
else:
    print("You are vunerable")