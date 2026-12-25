import pandas as pd

def preprocess_movies(movies_df):

    movies_df = movies_df.dropna(subset=["movieId", "title", "genres"])

    movies_df = movies_df.drop_duplicates(subset=["movieId"])

    movies_df["genres"] = movies_df["genres"].apply(
        lambda x: list(dict.fromkeys(genre.lower() for genre in x.split("|")))
        if isinstance(x, str)
        else x
    )

    return movies_df

def preprocess_ratings(ratings_df):

    ratings_df = ratings_df.dropna(subset=["movieId", "rating"])
    ratings_df = ratings_df.drop_duplicates(
        subset=["userId", "movieId"]
    )

    ratings_df = ratings_df.groupby("movieId")["rating"].agg(
        avg_rating="mean",
        rating_count="count"
    ).reset_index()

    return ratings_df

def preprocess_data(movies_df, ratings_df):

    movies_df = preprocess_movies(movies_df)
    ratings_df = preprocess_ratings(ratings_df)

    return movies_df, ratings_df