import streamlit as st
from ui.components import show_movie_card, show_section_title

def show_home():
    st.title("🎬 CineMatch")
    st.subheader("Your Next Favourite Movie Awaits!")

    st.write("Discover movies you'll love.")

    st.divider()

    show_section_title("🔎 Find Your Movie")

    movie_name = st.text_input(
        "Search by movie name",
        placeholder="e.g. Inception, Titanic..."
    )

    st.info("Movie search will be activated after module integration.")

    st.divider()

    show_section_title("🍿 Explore Movies")

    col1, col2, col3 = st.columns(3)

    col1.metric("Movie Collection", "Coming Soon")
    col2.metric("Genres", "Coming Soon")
    col3.metric("Recommendations", "Coming Soon")

    st.divider()

    st.info("✨ CineMatch recommendation system is under development.")
