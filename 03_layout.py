"""
Session 6 — Part 3: Layout (Columns, Expanders, Tabs, Sidebar)
--------------------------------------------------------------
Run with:   streamlit run 03_layout.py

By default everything stacks vertically. These tools let you arrange
content side-by-side, hide it, or move it out of the way.
The pattern is always the same:  `with <container>:` then indent.
"""

import streamlit as st

st.title("Layout Tools")

# ---- Columns: put things side by side ----
st.header("Columns")
col1, col2 = st.columns(2)          # two equal columns
with col1:
    st.subheader("Left side")
    st.write("This goes in the left column.")
with col2:
    st.subheader("Right side")
    st.write("This goes in the right column.")

# Columns can have different widths — [2, 1, 1] makes the first twice as wide
c1, c2, c3 = st.columns([2, 1, 1])
c1.write("Wide column")
c2.write("Narrow")
c3.write("Narrow")

st.divider()

# ---- Expander: optional content, hidden until clicked ----
st.header("Expander")
with st.expander("Click to see more details"):
    st.write("Here's extra info that doesn't need to be visible all the time.")
    st.write("Users click to expand it.")

# ---- Tabs: organize content into sections ----
st.header("Tabs")
tab1, tab2, tab3 = st.tabs(["Overview", "Details", "Settings"])
with tab1:
    st.write("This is the overview.")
with tab2:
    st.write("Detailed information goes here.")
with tab3:
    st.write("Settings live here.")

# ---- Sidebar: controls separate from the main content ----
# Anything prefixed with st.sidebar. shows up in the left panel.
st.sidebar.title("Filters")
category = st.sidebar.selectbox("Category", ["Books", "Movies", "Music"])
year = st.sidebar.slider("Year", 2000, 2026, 2026)

st.write(f"Showing **{category}** from **{year}**")
