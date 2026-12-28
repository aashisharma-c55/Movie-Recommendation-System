import streamlit as st
from ui.components import show_movie_card, show_section_title


def show_home(movies_df=None, ratings_df=None):

    st.title("🎬 CineMatch")
    st.subheader("Your Next Favourite Movie Awaits!")

    st.write("Discover movies you'll love.")

    st.divider()

    show_section_title("🔎 Search Movies")

    movie_name = st.text_input(
        "Search by movie name",
        placeholder="e.g. Inception, Titanic"
    )

    if movies_df is None or movies_df.empty:
        st.warning("Movie dataset is not connected yet.")
        return

    if movie_name:
        results = movies_df[
            movies_df["title"].str.contains(
                movie_name, case=False, na=False
            )
        ]

        if results.empty:
            st.warning("No movies found.")
        else:
            for _, movie in results.iterrows():
                show_movie_card(
                    movie["title"],
                    movie["genres"],
                    "N/A",
                    "N/A"
                )

    st.divider()

    show_section_title("🎭 Explore by Genre")

    genres = sorted({
        genre
        for genre_list in movies_df["genres"]
        if isinstance(genre_list, list)
        for genre in genre_list
    })

    if genres:
        selected_genre = st.selectbox("Select genre", genres)

        filtered = movies_df[
            movies_df["genres"].apply(
                lambda x: selected_genre in x
                if isinstance(x, list) else False
            )
        ]

        for _, movie in filtered.iterrows():
            show_movie_card(
                movie["title"], movie["genres"], "N/A", "N/A"
            )

    if ratings_df is not None and not ratings_df.empty:
        st.divider()
        show_section_title("⭐ Top Rated Movies")

        top_movies = ratings_df[
            ratings_df["rating_count"] >= 5
        ].sort_values(
            "avg_rating", ascending=False
        ).head(10).merge(movies_df, on="movieId")

        for _, movie in top_movies.iterrows():
            show_movie_card(
                movie["title"],
                movie["genres"],
                movie["avg_rating"],
                "N/A"
            )
