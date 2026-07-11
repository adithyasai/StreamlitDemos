"""
Session 6 — Mini-Project 1: Student Report Card
-----------------------------------------------
Run with:   streamlit run 05_report_card.py

Combines: sidebar, columns, number inputs, a button, metrics, and a chart.
"""

import streamlit as st

st.title("Student Report Card")

# Sidebar holds the "who is this" info, away from the scores.
with st.sidebar:
    st.header("Student Info")
    name = st.text_input("Name")
    student_class = st.selectbox("Class", ["9th", "10th", "11th", "12th"])

st.subheader("Subject Scores")

# Two columns of number inputs, side by side.
col1, col2 = st.columns(2)
with col1:
    math = st.number_input("Math", 0, 100, 75)
    science = st.number_input("Science", 0, 100, 75)
    english = st.number_input("English", 0, 100, 75)
with col2:
    history = st.number_input("History", 0, 100, 75)
    cs = st.number_input("Computer Science", 0, 100, 75)
    art = st.number_input("Art", 0, 100, 75)

# The report only generates when the button is clicked.
if st.button("Generate Report"):
    if not name:
        # Guard against empty input — good habit for real apps.
        st.error("Please enter the student's name.")
    else:
        scores = [math, science, english, history, cs, art]
        average = sum(scores) / len(scores)

        # Turn the numeric average into a letter grade.
        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 60:
            grade = "C"
        else:
            grade = "D"

        st.success(f"Report generated for {name}")

        # st.metric shows a big number with a label — great for dashboards.
        m1, m2, m3 = st.columns(3)
        m1.metric("Average", f"{average:.1f}")
        m2.metric("Grade", grade)
        m3.metric("Class", student_class)

        st.bar_chart(
            {
                "Subject": ["Math", "Sci", "Eng", "Hist", "CS", "Art"],
                "Score": scores,
            },
            x="Subject",
            y="Score",
        )
