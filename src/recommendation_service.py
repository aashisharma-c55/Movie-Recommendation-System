"""
Central service layer for the Movie Recommendation System.

Connects the frontend with recommendation modules.
"""

def search_movies(query, movies_df):
    """Search movies by title."""
    if not query or movies_df.empty:
        return movies_df.iloc[0:0]

    return movies_df[
        movies_df["title"].str.contains(
            query, case=False, na=False
        )
    ]


def get_movies_by_genre(genre, movies_df):
    """Filter movies by genre."""
    if not genre or movies_df.empty:
        return movies_df.iloc[0:0]

    return movies_df[
        movies_df["genres"].str.contains(
            genre, case=False, na=False
        )
    ]


def get_top_rated_movies(ratings_df, movies_df, limit=10):
    """Return top-rated movies."""
    if ratings_df.empty or movies_df.empty:
        return movies_df.iloc[0:0]

    average_ratings = ratings_df.groupby("movieId").agg(
        average_rating=("rating", "mean"),
        rating_count=("rating", "count")
    ).reset_index()

    top_movies = average_ratings[
        average_ratings["rating_count"] >= 5
    ].sort_values("average_rating", ascending=False).head(limit)

    return top_movies.merge(
        movies_df,
        left_on="movieId",
        right_on="movieId"
    )
