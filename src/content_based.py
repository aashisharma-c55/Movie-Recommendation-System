from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def build_genre_matrix(movies_df):
    encoder = MultiLabelBinarizer()
    genres = movies_df["genres"]
    genre_matrix = encoder.fit_transform(genres)
    return genre_matrix


def build_similarity_matrix(genre_matrix):
    similarity_matrix = cosine_similarity(genre_matrix)
    return similarity_matrix


def get_top_similar_indices(similarity_matrix, movie_index, top_n=10):
    scores = similarity_matrix[movie_index]

    sorted_indices = np.argsort(scores)[::-1]
    sorted_indices = sorted_indices[sorted_indices != movie_index]

    return sorted_indices[:top_n]


def get_recommended_movies(movies_df, movie_indices):
    return movies_df.iloc[movie_indices]


def recommend_movies(movies_df, movie_id, top_n=10):

    movie_indices = np.flatnonzero(
        movies_df["movieId"].to_numpy() == movie_id
    )

    if len(movie_indices) == 0:
        return movies_df.iloc[0:0]

    movie_index = movie_indices[0]

    genre_matrix = build_genre_matrix(movies_df)
    similarity_matrix = build_similarity_matrix(genre_matrix)

    top_indices = get_top_similar_indices(
        similarity_matrix, movie_index, top_n
    )

    return get_recommended_movies(movies_df, top_indices)
def get_similar_movies_by_id(movie_id, movies_df, limit=10):
    """Return movies similar to the selected movie."""

    if movies_df.empty:
        return movies_df.iloc[0:0]

    return get_similar_movies(movies_df, movie_id, limit)