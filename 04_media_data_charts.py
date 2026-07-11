"""
Session 6 — Part 4: Data, Charts, Media, and Progress
-----------------------------------------------------
Run with:   streamlit run 04_media_data_charts.py

Tables and charts are first-class in Streamlit — usually one line each.
"""

import time
import streamlit as st

st.title("Data, Charts, Media & Progress")

# ---- Showing data ----
st.header("Tables")
data = {
    "Name": ["Aanya", "Rohan", "Priya", "Karan"],
    "Score": [92, 85, 78, 88],
    "Grade": ["A", "B", "B", "B"],
}
st.subheader("st.dataframe — interactive (sort & scroll)")
st.dataframe(data)

st.subheader("st.table — simple & static")
st.table(data)

# ---- Quick charts (one line each) ----
st.header("Charts")
sales = {
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Sales": [120, 180, 150, 200, 170],
}
st.line_chart(sales, x="Day", y="Sales")
st.bar_chart(sales, x="Day", y="Sales")
st.area_chart(sales, x="Day", y="Sales")

# ---- Media (uncomment when you have real files/URLs) ----
st.header("Media")
st.caption("These need real files or URLs — shown here as a reference.")
# st.image("photo.jpg", caption="A photo", width=300)
# st.image("https://example.com/image.png")   # URLs work too
# st.video("video.mp4")
# st.audio("song.mp3")

# ---- Progress bar: for tasks where you know how far along you are ----
st.header("Progress & Feedback")
if st.button("Start processing"):
    bar = st.progress(0)
    for i in range(100):
        time.sleep(0.02)
        bar.progress(i + 1)   # update from 1 to 100
    st.success("Done!")

# ---- Spinner: for tasks where you DON'T know how long it takes ----
if st.button("Load something"):
    with st.spinner("Loading..."):
        time.sleep(2)          # pretend we're doing slow work
        result = "Some result"
    st.write(result)
