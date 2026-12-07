import streamlit as st


st.title("Welcome To Escape The Castle")

if "name" not in st.session_state:
    st.session_state.name = ""
if "health" not in st.session_state:
    st.session_state.health = 100
if "inventory" not in st.session_state:
    st.session_state.inventory = []
if "scene" not in st.session_state:
    st.session_state.scene = "start"
if "result" not in st.session_state:
    st.session_state.result = ""


if st.session_state.scene == "start":
    st.subheader("Create your Character")
    entered_name = st.text_input("What is your name?")

    if st.button("Start Adventure"):
        if entered_name.strip():
            st.session_state.name = entered_name.strip()
            st.session_state.scene = "cell"
            st.session_state.result = ""
            st.rerun()
        else:
            st.warning("Please enter your name first")

elif st.session_state.scene == "cell":
    st.subheader("The Cell")
    st.write("You wake up in a dark castle cell.")
    st.write("You can see a door, a window and an old bed.")

    if st.button("Investigate the Door"):
        st.session_state.result = "You look through the bars, but it is too dark."

    if st.button("Investigate the Window"):
        st.session_state.result = ("You walk up to the window and see smoke in the distance, but there is no way out.")

    if st.button("Investigate the Bed"):
        if "pin" not in st.session_state.inventory:
            st.session_state.inventory.append("pin")
            st.session_state.result = "You found a pin!"
        else:
            st.session_state.result = "There is nothing else under the bed."

    if st.session_state.result:
        st.info(st.session_state.result)

    if "pin" in st.session_state.inventory:
        if st.button("Unlock the door and continue"):
            st.session_state.scene = "hallway"
            st.session_state.result = ""
            st.rerun()

elif st.session_state.scene == "hallway":
    st.subheader("The Hallway")
    st.write("You enter a long, dark hallway.")
    st.write("You notice an open cell with a box.")

    if st.button("Open the box"):
        if "armour" not in st.session_state.inventory:
            st.session_state.inventory.append("armour")
            st.session_state.result = "You found armour!"
        else:
            st.session_state.result = "The box is empty."

    if st.button("Leave the box"):
        st.session_state.result = "You decide to leave the box alone."

    if st.session_state.result:
        st.info(st.session_state.result)