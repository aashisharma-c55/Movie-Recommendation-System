import streamlit as st


def show_movie_card(title, genre, rating, year):

    st.markdown(
        f"""
        <div style="
            background-color: #202435;
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 15px;
            border: 1px solid #34394d;
        ">
            <h3 style="color: #ffcc70;">🎬 {title}</h3>
            <p style="color: white;">Genre: {genre}</p>
            <p style="color: white;">⭐ Rating: {rating}</p>
            <p style="color: white;">Year: {year}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_section_title(title):
    st.markdown(f"## {title}")
