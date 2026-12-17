
import os

import random
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors

if load_dotenv is not None:
    load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=api_key) if api_key else None


st.set_page_config(page_title="The Ruined ages.", page_icon="swamp_icon.svg", layout="centered")
st.markdown(
    '<h1 style="font-weight: 700; font-style: italic;">'
    '<span style="color: #8B4513;">The Ruiend </span>'
    '<span style="color: #228B22;">ages.</span>'
    '</h1>',
    unsafe_allow_html=True,
)

#game setup
if "game_started" not in st.session_state:
    st.session_state.game_started=False

def start_game(name):
    st.session_state.game_started=True
    st.session_state.player_name=name
    st.session_state.health=50
    st.session_state.max_health=100
    st.session_state.inventory=[]
    st.session_state.rooms = ["swamp", "village", "desert", "dungeon", "boss room", "church"]
    st.session_state.room_number = 0
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.session_state.action_complete = False
    st.session_state.church_riddle_attempts = 0
    st.session_state.church_slay_offered = False

def restart_game():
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
    return st.session_state.rooms[st.session_state.room_number]

def generate_story(area, action, outcome, fallback):
    if client is None:
        st.info("GEMINI_API_KEY is not set; showing the built-in story.")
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
    st.header(title)
    st.write(description)
 
def show_player_info():
    st.subheader(f"🧑 {st.session_state.player_name}")
    leftCol, rightCol = st.columns(2)
    with leftCol:
        st.write(f"❤️ Health: {st.session_state.health} / {st.session_state.max_health}")
        st.progress(st.session_state.health / st.session_state.max_health)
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
    kind = st.session_state.result_type
    message = st.session_state.result_message
    value=st.session_state.result_value
    if kind == "item":
        st.success(f"NEW ITEM: {st.session_state.result_value}" )
        st.write(message)
    elif kind == "damage":
        st.error(f"💔 DAMAGE: You lose {value} health.")
        if message:
            st.write(message)
    elif kind == "heal":
        st.success(f"💚 HEALED: You recover {value} health.")
        if message:
            st.write(message)
    elif kind == "success":
        st.success(message)
    else:
        st.info(message)

def show_continue_button(text ="Continue"): 
    if st.button(text):
        continue_game()

def add_item(item):
    if item not in st.session_state.inventory:
        st.session_state.inventory.append(item)

def has_item(item):
    return item in st.session_state.inventory

def remove_item(item):
    if has_item(item):
        st.session_state.inventory.remove(item)

def take_damage(amount):
    old_health = st.session_state.health
    st.session_state.health = max(0, old_health - amount)
    return old_health - st.session_state.health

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
            actual_damage = take_damage(damage)
            story = generate_story(room, action, failure_outcome, failure_fallback)
            set_result("damage", story, actual_damage)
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
    if st.session_state.room_number >= len(st.session_state.rooms):
        st.balloons()
        st.title("🏆 Victory!")
        st.success(f"You solved the riddle and escaped the church, {st.session_state.player_name}!")
        st.write("You have escaped the ruined lands. Your adventure is complete.")
        if st.button("Play again", key="play_again"):
            restart_game()
        st.stop()

    show_player_info()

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
                if st.button("buy a some armour"):
                    add_item("armour")
                    healed = heal_player(50)
                    set_result("heal", "The armour restores some health!", healed)
                         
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
                    set_result("stat boost", "You find great power and receive a stat boost!")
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
                damage = 10 if has_item("armour") else 20
                actual_damage = take_damage(damage)
                set_result("damage", "You slowly walk towards the dungeon and fight off the knight, then continue.", actual_damage)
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
                chance_encounter(
                    "⚔️ Fight the Orc",
                    "The boss room",
                    "fight the Orc",
                    4,
                    "You fend off the Orc and can march on.",
                    "You defeat the Orc and can march on.",
                    "The Orc wounds you badly before you try escape.",
                    "The Orc wounds you before you try escape.",
                    25,
                    "armour"
                )
            with right:
                chance_encounter(
                    "🏃 Run past",
                    "The boss room",
                    "run past the Orc",
                    3,
                    "You escape past the Orc without injury.",
                    "You sprint past the Orc and escape the boss room.",
                    "The Orc catches you and leaves you injured.",
                    "The Orc catches you and leaves you injured.",
                    15,
                    "Great power"
                )
        else:
            show_result()
            if st.session_state.result_type == "damage":
                if st.button("Face the Orc again"):
                    st.session_state.action_complete = False
                    st.session_state.result_type = ""
                    st.session_state.result_message = ""
                    st.session_state.result_value = ""
                    st.rerun()
            else:
                show_continue_button("Continue to the exit")

    elif area == "church":
        show_area("The ruined church", "A pope blocks your escape. Solve the riddle to open it.")
        if not st.session_state.action_complete:
            if st.session_state.church_slay_offered:
                st.warning("You have failed the riddle three times. Do you wish to slay the pope?")
                left, right = st.columns(2)
                with left:
                    if st.button("Yes, slay the pope"):
                        if roll_dice(6) <= 3:
                            st.session_state.health = 0
                            st.rerun()
                        else:
                            set_result("success", "You slay the pope and force the church door open. You escape!")
                with right:
                    if st.button("No, keep solving"):
                        st.session_state.church_riddle_attempts = 0
                        st.session_state.church_slay_offered = False
                        st.rerun()
            else:
                st.write("I speak without a mouth and hear without ears. I have no body, but come alive with the wind. What am I?")
                with st.form("church_riddle_form"):
                    answer = st.text_input("Your answer")
                    submitted = st.form_submit_button("Answer the riddle")

                if submitted:
                    if answer.strip().casefold() == "echo":
                        set_result("success", "The echo answers, and the church door swings open. You escape!")
                    else:
                        st.session_state.church_riddle_attempts += 1
                        if st.session_state.church_riddle_attempts >= 3:
                            st.session_state.church_slay_offered = True
                            st.rerun()
                        else:
                            remaining = 3 - st.session_state.church_riddle_attempts
                            st.error(f"That is not the answer. Try again. {remaining} {'try' if remaining == 1 else 'tries'} remaining.")
        else:
            show_result()
            show_continue_button("Finish the journey")

    else:
        show_result()
        show_continue_button()