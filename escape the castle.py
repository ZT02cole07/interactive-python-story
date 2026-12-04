import random

# intro
def introduction():
    print("Welcome to Escape the Castle!")

    player_name = input("Enter Your Name ")
    print("Welcome " + player_name)

    player_age = input("Please Enter Your Age ")
    has_weapon = False
    while not has_weapon:
        player_weapon = input(f"What weapon would you like, {player_name}? (sword, sickle, axe, shield, scythe)").lower()

        if player_weapon == "sword":
            print("You have chosen the sword.")
            has_weapon = True
        elif player_weapon == "sickle":
            print("You have chosen the sickle.")
            has_weapon = True
        elif player_weapon == "axe":
            print("You have chosen the axe.")
            has_weapon = True
        elif player_weapon == "shield":
            print("You have chosen the shield.")
            has_weapon = True
        elif player_weapon == "scythe":
            print("You have chosen the scythe.")
            has_weapon = True
        else:
            print("Unknown weapon. Please choose one from the list.")
           

    hp = 100
    stamina = 100
    gems = False
    inventory = []

    print(f"\n***Hi {player_name}, these are your stats***")
    print(f"HP: {hp}")
    print(f"Stamina: {stamina}")
    print(f"Gems: {gems}")

    return player_name, player_weapon, inventory

# cell scene
def cell(player_name, player_weapon, inventory):
    print(f"\n{player_name}, you find yourself in a dark cell.")
    print("You hear the sound of chains bashing together and thuds echoing down the hallway...")
    print("\nYour story starts here")
    print("You have awoken in a dark cell.")

    has_item = False
    while not has_item:
        choice = input("\nWould you like to investigate the door, window, or bed? ").lower()

        if choice == "door":
            print("You walk up to the door and look through the bars, but see no way out.")
        elif choice == "window":
            print(f"{player_name} checks the window.")
            print("You can see smoke from afar, but there isn't a way out.")
        elif choice == "bed":
            print("You search under the bed and find a pin.")
            inventory.append("pin")
            has_item = True
            print("TIP: Use this to pick the lock.")
        else:
            print("Please choose door, window, or bed.")

    print("\nYou pick the cell door's lock and enter a dark, gloomy hallway.")

# hallway
def hallway(player_name, inventory):
    print("You walk down the hallway and see an open cell with a box.")

    choose = input("Would you like to open the box? Yes or No ").lower()

    if choose == "yes":
        print("You have found armour!")
        inventory.append("armour")
    else:
        print("You have chosen to leave the box alone.")

    print(f"\nYour inventory: {inventory}")
    if "armour" in inventory:
        print("You have equipped armour.")
    else:
        print("You are vulnerable.")

    print(f"\n{player_name} walks down the hallway and sees another door!")

#fight scene
def fight(player_name, player_weapon, inventory):
    mob_list = ["goblin", "guard", "zombie", "witch"]
    mob_pick = random.choice(mob_list)
    print(f"A {mob_pick} wants to fight.")

    has_choice = False
    while not has_choice:
        action = input(f"Would you like to take on the {mob_pick}? Yes or No ").lower()

        if action == "yes":
            print(f"Get ready to fight the {mob_pick}!")
            has_choice = True
        elif action == "no":
            print("You can't continue until you defeat the enemy.")
        else:
            print("Please enter yes or no.")

    print(f"\nYou fight off the {mob_pick} and continue through the door.")

#libarry scene
def library(player_name, inventory):
    print(f"{player_name} has entered a new area!")
    print("You walk around the library and find a desk with a locked drawer.")
    choice = input("Would you like to pick the drawer's lock? Yes or No ").lower()

    if choice == "yes":
        if "pin" in inventory:
            print("You have found door code!")
            inventory.append("door code")
            print(f"\nYour inventory: {inventory}")
            print("TIP: Read this to figure out a way to escape.")
        else:
            print("You need the pin to pick the lock.")
        print(f"\n {player_name} continues looking around the libarry and finds a door!")
        print("You enter the door and a meeted with more enemys!!!")

#fight scene
        mob_list = ["goblin", "guard", "zombie", "witch"]
        mob_pick = random.choice(mob_list)
        print(f"A {mob_pick} wants to fight.")
        
        has_choice = False
        while not has_choice:
            action = input(f"Would you like to take on the {mob_pick}? Yes or No ").lower()
            if action == "yes":
                print(f"Get ready to fight the {mob_pick}!")
                has_choice = True
            elif action == "no":
                print("You can't continue until you defeat the enemy.")
            else:
                print("Please enter yes or no.")
        
    print(f"\nYou fight off the {mob_pick} and continue through the door.")

#escape scene
def escape(player_name):
    password = "456"
    print("You have reached the end door!")

    attempts = 3
    while attempts > 0:
        guess = input("Guess the 3-digit password: ").strip()

        if guess == password:
            print(f"Correct! The door opens, {player_name}.")
            print("\n  YOU HAVE ESCAPED!!!")
            return

        attempts -= 1
        if attempts > 0:
            print(f"Wrong password. {attempts} attempt(s) remaining.")
        else:
            print("Wrong password. The door remains locked.")

def play_game():
    player_name, player_weapon, inventory = introduction()
    cell(player_name, player_weapon, inventory)
    hallway(player_name, inventory)
    fight(player_name, player_weapon, inventory)
    library(player_name, inventory)
    escape(player_name)


play_game()