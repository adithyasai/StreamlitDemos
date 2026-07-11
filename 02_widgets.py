"""
Session 6 — Part 2: Input Widgets
---------------------------------
Run with:   streamlit run 02_widgets.py

Every widget returns the CURRENT value the user has chosen. Because the
script re-runs on every interaction, that variable always holds the
latest value. You read it like a normal Python variable.
"""

# import statements
import streamlit as st
from datetime import date

st.title("Every Widget You'll Need")

# ---- Text ----
st.header("Text")
name = st.text_input("Your name")                       # one line
bio = st.text_area("Tell me about yourself", height=100)  # multi-line
st.write("Hello,", name if name else "stranger")

# ---- Numbers ----
st.header("Numbers")
# value = default shown; step = how much each +/- click changes it
age = st.number_input("Your age", min_value=0, max_value=120, value=18)
price = st.number_input("Price", min_value=0.0, value=100.0, step=0.5)

# ---- Slider (great for picking from a range) ----
st.header("Sliders")
score = st.slider("Pick a score", 0, 100, 50)        # min, max, default
temp = st.slider("Temperature", -10.0, 50.0, 22.5)   # floats work too
st.write(f"Score: {score}, Temp: {temp}")

# ---- Dropdown: pick exactly ONE ----
st.header("Selectbox (pick one)")
language = st.selectbox(
    "Favorite programming language",
    ["Python", "JavaScript", "Java", "C++", "Go"],
)

# ---- Multiselect: pick ANY NUMBER (returns a list) ----
st.header("Multiselect (pick many)")
hobbies = st.multiselect(
    "Your hobbies",
    ["Reading", "Gaming", "Cooking", "Sports", "Music", "Coding"],
)
st.write("You picked:", hobbies)

# ---- Radio: like selectbox, but all options visible ----
st.header("Radio buttons")
gender = st.radio("Gender", ["Male", "Female", "Other", "Prefer not to say"])

# ---- Checkbox: True / False ----
st.header("Checkbox")
agreed = st.checkbox("I agree to the terms")
if agreed:
    st.success("Thanks for agreeing.")

# ---- Date & time ----
st.header("Date & Time")
birthday = st.date_input("Your birthday", value=date(2008, 1, 1))
chosen_time = st.time_input("Pick a time")

# ---- File upload (returns None until a file is chosen) ----
st.header("File upload")
uploaded_file = st.file_uploader("Choose a file", type=["txt", "csv"])
if uploaded_file is not None:
    content = uploaded_file.read().decode("utf-8")
    st.text(content)

# ---- Color picker ----
st.header("Color picker")
color = st.color_picker("Pick a color", "#FF6F61")
st.write(f"You picked {color}")
