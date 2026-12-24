import streamlit as st

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommendation System")

st.write("Discover movies you'll love with Machine Learning!")

st.info("Our recommendation system is under development.")

movie_name = st.text_input("Search for a movie")

if st.button("Search"):
    if movie_name:
        st.write(f"Searching for: {movie_name}")
    else:
        st.warning("Please enter a movie name.")
