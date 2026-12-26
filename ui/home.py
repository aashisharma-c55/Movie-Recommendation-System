import streamlit as st


def show_home():

    st.title("🎬 CineMatch")

    st.subheader("Your Next Favourite Movie Awaits!")

    st.write(
        "Discover movies you'll love, "
        "explore different genres and find "
        "your next movie to watch."
    )

    st.divider()

    st.markdown("### 🔎 Find Your Movie")

    movie_name = st.text_input(
        "Search by movie name",
        placeholder="e.g. Inception, Titanic..."
    )

    if movie_name:
        st.info(f"Your search: {movie_name}")

    st.divider()

    st.markdown("### 🍿 Explore Movies")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Movie Collection", "Coming Soon")

    with col2:
        st.metric("Genres", "Coming Soon")

    with col3:
        st.metric("Recommendations", "Coming Soon")

    st.divider()

    st.info(
        "✨ Our movie collection and "
        "recommendation features are coming soon!"
    )
