
"""
Central service layer for the Movie Recommendation System.

Connects the frontend with recommendation modules.
"""
from src.content_based import recommend_movies as get_similar_movies
from src.search import search_movies as search_movies_by_title


def search_movies(query, movies_df):
    """Search movies by title."""

    if not isinstance(query, str) or not query.strip() or movies_df.empty:
        return movies_df.iloc[0:0]

    return search_movies_by_title(movies_df, query)


def get_movies_by_genre(genre, movies_df):
    """Filter movies by genre."""

    if not genre or movies_df.empty:
        return movies_df.iloc[0:0]

    genre = genre.lower().strip()

    return movies_df[
        movies_df["genres"].apply(
            lambda genres: genre in genres
            if isinstance(genres, list)
            else False
        )
    ]


def get_top_rated_movies(ratings_df, movies_df, limit=10):
    """Return top-rated movies."""

    if ratings_df.empty or movies_df.empty:
        return movies_df.iloc[0:0]

    top_movies = ratings_df[
        ratings_df["rating_count"] >= 5
    ].sort_values(
        "avg_rating", ascending=False
    ).head(limit)

    return top_movies.merge(
        movies_df,
        on="movieId"
    )
def get_similar_movies_by_id(movie_id, movies_df, limit=10):
    """Return movies similar to the selected movie."""

    if movies_df.empty:
        return movies_df.iloc[0:0]

    return get_similar_movies(movies_df, movie_id, limit)
