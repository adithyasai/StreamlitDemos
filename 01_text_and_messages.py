"""
Session 6 — Part 1: Displaying Text, Info, and Message Boxes
------------------------------------------------------------
Run with:   streamlit run 01_text_and_messages.py

KEY IDEA: A Streamlit script runs TOP TO BOTTOM every time the user
interacts with the page. You just add elements in order; Streamlit
draws them on the screen. No callbacks, no event handlers needed.
"""
# this is import statement
import streamlit as st

# ---- Ways to display text (pick the right size for the job) ----
st.title("This is a Title")          # biggest heading
st.header("This is a Header")        # smaller
st.subheader("This is a Subheader")  # smaller still

st.write("Regular text. `st.write` is your everyday workhorse.")
# st.write is "smart": pass it strings, numbers, lists, dicts, charts...
st.write("It even understands data:", {"language": "Python", "year": 2005})

st.markdown("**Bold**, *italic*, `code`, and [links](https://python.org) all work.")
st.caption("Small grey text — good for hints or notes.")

# st.code shows a syntax-highlighted code block (not executed, just displayed)
st.code("print('Hello, world!')", language="python")

st.divider()  # a horizontal line to separate sections

# ---- Styled message boxes: green / blue / yellow / red ----
# These are perfect for giving the user feedback.
st.success("Saved successfully!")   # green
st.info("Just so you know...")      # blue
st.warning("Be careful here.")      # yellow
st.error("Something went wrong.")   # red
