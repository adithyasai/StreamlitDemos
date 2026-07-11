"""
Session 6 — Mini-Project 3: Personal Dashboard
----------------------------------------------
Run with:   streamlit run 07_dashboard.py

Combines tabs, text inputs, list processing, saving to a file, and dates.
"""

import streamlit as st
from datetime import datetime

st.title("My Dashboard")

# Three tabs organize the dashboard into sections.
tab1, tab2, tab3 = st.tabs(["Profile", "Goals", "Notes"])

# ---- Profile tab ----
with tab1:
    st.header("About Me")
    name = st.text_input("Name", "Aanya")
    age = st.number_input("Age", 10, 25, 16)
    favorite_subject = st.selectbox(
        "Favorite Subject", ["Math", "Science", "English", "History", "Art"]
    )
    st.write(f"Hi, I'm {name}. I'm {age} years old and I love {favorite_subject}.")

# ---- Goals tab ----
with tab2:
    st.header("My Goals")
    goals = st.text_area("List your goals for this year (one per line)")
    if goals:
        # Split the text box into individual lines.
        goal_list = goals.split("\n")
        st.write(f"You have **{len(goal_list)}** goals.")
        # enumerate(..., 1) numbers them starting at 1.
        for i, goal in enumerate(goal_list, 1):
            if goal.strip():   # ignore blank lines
                st.write(f"{i}. {goal}")

# ---- Notes tab ----
with tab3:
    st.header("Quick Note")
    note = st.text_area("Write something...")
    if st.button("Save"):
        # Write the note to a file on disk.
        with open("note.txt", "w") as f:
            f.write(note)
        st.success("Saved!")

    # strftime formats today's date nicely, e.g. "Monday, 06 July 2026".
    st.caption(f"Today is {datetime.now().strftime('%A, %d %B %Y')}")
