import streamlit as st

st.title("Greeting App")
name = st.text_input("What's your name?")
if st.button("Greet me"):
    st.write(f"Hello, {name}!")