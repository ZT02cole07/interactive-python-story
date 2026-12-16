
import os

import random
import streamlit as st
from dotenv import load_dotenv
from google import genai

if load_dotenv is not None:
    load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=api_key)if api_key is not None else None


st.set_page_config(page_title="The Ruined ages.", page_icon="swamp_icon.svg", layout="centered")
st.title("The Ruiend ages.")

#game setup
if "game_started" not in st.session_state:
    st.session_state.game_started=False

def start_game(name):
    st.session_state.game_started=True
    st.session_state.player_name=name
    st.session_state.health=100
    st.session_state.max_health=100
    st.session_state.inventory=[]
    st.session_state.rooms = ["swamp", "village", "desert", "dungeon", "boss room", "church"]
    st.session_state.room_number = 0
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.session_state.action_complete = False

def restart_game():
    """clear the last action and continue to next area"""
    st.session_state.clear()
    st.rerun()

def continue_game():
    st.session_state.room_number += 1
    st.session_state.action_complete=False
    st.session_state.result_type=""
    st.session_state.result_message=""
    st.session_state.result_value=""
    st.rerun()

def get_current_area():
    """use area number to find name of current area"""
    return st.session_state.rooms[st.session_state.room_number]

def generate_story(area, action, outcome, fallback):
    """Ask Gemini to narrate an event, as in the final app."""
    if client is None:
        return fallback

    inventory_text = ", ".join(st.session_state.inventory)

    prompt =f"""
    

You are the story teller for a medivil style game called the ruiend ages.

Player: {st.session_state.player_name}
area:{area}
Health:{st.session_state.health} / {st.session_state.max_health}
Inventory:{inventory_text}

Action: {action}
Outcome:{outcome}

Describe what happens in 25-50 words.

Use second person.
Use atmospheric medivil language.
Do not change the outcome.
Do not change health or inventory.
Do not introduce new choices.

"""
    try:
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
            generation_config={"thinking_level": "minimal"}
        )
        if interaction.output_text:
            return interaction.output_text
        return fallback
    except Exception as error:
        st.error(f"Gemini error: {error} ")
        return fallback

#reusable display function

def show_area(title, description):
    """Display a area heading and its description."""
    st.header(title)
    st.write(description)
 
def show_player_info():
    """show  player info in the main page."""
    st.subheader(f"🧑 {st.session_state.player_name}")
    leftCol, rightCol = st.columns(2)
    with leftCol:
        st.write(f"❤️ Health: {st.session_state.health} / {st.session_state.max_health}")
    with rightCol:
        st.write(f"🎒 Inventory: {', '.join(st.session_state.inventory)}")
    st.caption(f"Room {st.session_state.room_number + 1} of {len(st.session_state.rooms)}")
    st.divider()

def set_result(result_type, message, value=""):
    st.session_state.result_type=result_type
    st.session_state.result_message=message
    st.session_state.result_value=value
    st.session_state.action_complete=True
    st.rerun()

def show_result():
    """Show a message based on the saved result."""
    kind = st.session_state.result_type
    message = st.session_state.result_message
    value=st.session_state.result_value
    if kind == "item":
        st.success(f"NEW ITEM: {st.session_state.result_value}" )
        st.write(message)
    elif kind == "damage":
        st.error(f"💔 DAMAGE: You lose {value} health.")
    elif kind == "heal":
        st.success(f"💚 HEALED: You recover {value} health.")
    elif kind == "success":
        st.success(message)
    else:
        st.info(message)

def show_continue_button(text ="Continue"):
    """can only Continue if room action is finished."""  
    if st.button(text):
        continue_game()

def add_item(item):
    """Avoid duplicate items when a button is clicked again."""
    if item not in st.session_state.inventory:
        st.session_state.inventory.append(item)

def has_item(item):
    return item in st.session_state.inventory

def remove_item(item):
    if has_item(item):
        st.session_state.inventory.remove(item)

def take_damage(amount):
    st.session_state.health = max(0, st.session_state.health - amount)

def heal_player(amount):
    old_health = st.session_state.health
    st.session_state.health = min(st.session_state.max_health, st.session_state.health + amount)
    return st.session_state.health - old_health

#game mechanics
def roll_dice(maxNumber):
    return random.randint(1,maxNumber)

def chance_encounter(button_text, room, action, success_number, success_outcome,
success_fallback, failure_outcome, failure_fallback, damage, bonus_item = ""):
      if st.button(button_text):
        roll = roll_dice(6)

        if bonus_item != "" and has_item(bonus_item):
            roll += 2

        if roll >= success_number:
            story = generate_story(room, action, success_outcome, success_fallback)
            set_result("success", story)
        else:
            take_damage(damage)
            story = generate_story(room, action, failure_outcome, failure_fallback)
            set_result("damage", story, damage)
 
        st.rerun()

#start screen
if not st.session_state.game_started:
    st.write("You start off in a cabbin in the swamp. You need to escape the cabin ")
    st.subheader("Create your Character:")
    entered_name = st.text_input("Enter your name?")
    if st.button("Start Adventure"):
        if entered_name.strip():
           start_game(entered_name.strip())
           st.rerun()
        else:
            st.warning("Please enter your name first")

else:
    show_player_info()

    if st.session_state.room_number >= len(st.session_state.rooms):
        st.success(f"You escaped the Church, {st.session_state.player_name}!")
        if st.button("Play again"):
            restart_game()
        st.stop()

    if st.session_state.health <= 0:
        show_area("💀 Game Over", "You were not worthy enough, The Church has slain another victim.")
        st.error("You did not escape the Church")
        if st.button("🔄 Try Again"):
            restart_game()
        st.stop()

    area = get_current_area()

    # Swamp scene
    if area == "swamp":
        show_area("The swamp", "You wake up in a cabbin. You need to try and escape")
        show_continue_button("You find a hammer to smash the door and leave!")

    # village scene
    elif area == "village":
        show_area("The village", "You have come across a village. \n You see a blacksmith")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("buy a weapon/armour"):
                    add_item("armour")
                    set_result("item", "You found armour!")
                         
            with right:
                if st.button("Leave the blacksmith"):
                    set_result("success", "You decide to leave the village.")
        else:
            show_result()
            show_continue_button()

    # desert scene
    elif area == "desert":
        show_area("🏜️ The Desert", "Here lies great power that will increase your stats.")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("🔎 Investigate"):
                    if "Great power" not in st.session_state.inventory:
                        st.session_state.inventory.append("Great power")
                    set_result("item", "You find Great power.", "Great power")
            with right:
                if st.button("🚪 Leave the desert"):
                    set_result("story", "You leave the desert without aquiring the great power.")
        else:
            show_result()
            show_continue_button()

    # dungeon scene
    elif area == "dungeon":
        show_area("dungeon", "A strange purple mist is coming from ahead.")
        if not st.session_state.action_complete:
            if st.button("investigate where the mist is coming from"):
                set_result("story", "You slowly walk towoards the dungeon. You feel hopeful.")
                set_result(" story", "you find a guard and take him on!")
            if st.button("🚪 Leave it alone"):
                set_result("story", "You leave the dungeon behind.")
        else:
            show_result()
            show_continue_button()

    # boss room scene
    elif area == "boss room":
        show_area("The boss room", "A fearsome Orc blocks the exit.")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("⚔️ Fight the Orc"):
                    outcome = "You fend off the Orc and can march on."
                    story = generate_story(
                        "The boss Room",
                        "fight the Orc",
                        outcome,
                        "You dodge the knight's sword and hit him with a killer blow"
                    )
                    set_result("success", story)
            with right:
                if st.button("🏃 Run past"):
                    outcome = "You escape past the Orc without injury."
                    story = generate_story(
                        "The boss Room",
                        "run past the Orc",
                        outcome,
                        "You sprint away from the Orc and look for a way to escape the boss room.",
                    )
                    set_result("success", story)
        else:
            show_result()
            show_continue_button("Continue to the exit")

    elif area == "church":
        show_area("The ruined church", "The church doors stand open. Your escape is within reach.")
        if not st.session_state.action_complete:
            if st.button("Enter the church"):
                set_result("success", "You cross the threshold and escape the ruined lands.")
        else:
            show_result()
            show_continue_button("Finish the journey")

    else:
        show_result()
        show_continue_button()