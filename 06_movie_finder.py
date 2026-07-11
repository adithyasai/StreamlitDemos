"""
Session 6 — Mini-Project 2: Movie Recommendation App
----------------------------------------------------
Run with:   streamlit run 06_movie_finder.py

Shows how selections filter a list of data. Because the script re-runs
on every change, the results update live as the user moves the sliders.
"""

import streamlit as st

# Our "database" — just a list of dictionaries.
movies = [
    {"title": "Inception",       "genre": "Sci-Fi", "year": 2010, "rating": 8.8},
    {"title": "The Dark Knight", "genre": "Action", "year": 2008, "rating": 9.0},
    {"title": "Interstellar",    "genre": "Sci-Fi", "year": 2014, "rating": 8.6},
    {"title": "The Godfather",   "genre": "Drama",  "year": 1972, "rating": 9.2},
    {"title": "Parasite",        "genre": "Drama",  "year": 2019, "rating": 8.5},
    {"title": "Spider-Man",      "genre": "Action", "year": 2002, "rating": 7.4},
    {"title": "La La Land",      "genre": "Drama",  "year": 2016, "rating": 8.0},
]

st.title("Movie Finder")

# Filters live in the sidebar.
with st.sidebar:
    st.header("Filters")
    selected_genre = st.selectbox("Genre", ["All", "Sci-Fi", "Action", "Drama"])
    min_rating = st.slider("Minimum Rating", 0.0, 10.0, 7.0)
    # A "range" slider — passing a tuple as the default gives two handles.
    year_range = st.slider("Year Range", 1970, 2026, (2000, 2026))

# Filtering logic: skip any movie that fails a condition.
filtered = []
for movie in movies:
    if selected_genre != "All" and movie["genre"] != selected_genre:
        continue
    if movie["rating"] < min_rating:
        continue
    if not (year_range[0] <= movie["year"] <= year_range[1]):
        continue
    filtered.append(movie)

st.subheader(f"Found {len(filtered)} movies")

# Display each match as a little "card".
for movie in filtered:
    with st.container():
        left, right = st.columns([3, 1])
        with left:
            st.write(f"**{movie['title']}** ({movie['year']})")
            st.caption(f"Genre: {movie['genre']}")
        with right:
            st.metric("Rating", movie["rating"])
        st.divider()
