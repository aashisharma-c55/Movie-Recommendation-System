import streamlit as st

def show_home():

    st.title("🎬 Welcome to CineMatch")

    st.subheader("Discover movies you'll love!")

    st.write(
        "Find your next favourite movie "
        "based on your interests."
    )

    st.text_input(
        "Search for a movie",
        placeholder="Enter movie name..."
    )

    st.write("### Explore Movies 🍿")

    st.info("Your movie collection will appear here.")
