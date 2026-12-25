
import pandas as pd
import numpy as np

from src.content_based import (
    build_genre_matrix,
    build_similarity_matrix,
    get_top_similar_indices,
    get_recommended_movies,
    recommend_movies
)


def sample_movies():
    return pd.DataFrame({
        "movieId": [1, 2, 3, 4, 5],
        "title": [
            "Avatar",
            "Jumanji",
            "Toy Story",
            "Toy Story 2",
            "Spiderman"
        ],
        "genres": [
            ["action", "adventure", "sci-fi"],
            ["adventure", "fantasy"],
            ["animation", "comedy"],
            ["animation", "comedy"],
            ["action", "adventure"]
        ]
    })


def test_build_genre_matrix():
    movies = sample_movies()

    result = build_genre_matrix(movies)

    assert result.shape[0] == 5


def test_build_similarity_matrix():
    movies = sample_movies()
    genre_matrix = build_genre_matrix(movies)

    result = build_similarity_matrix(genre_matrix)

    assert result.shape == (5, 5)
    assert np.allclose(np.diag(result), 1.0)


def test_get_top_similar_indices():
    movies = sample_movies()
    genre_matrix = build_genre_matrix(movies)
    similarity_matrix = build_similarity_matrix(genre_matrix)

    result = get_top_similar_indices(
        similarity_matrix, 2, 4
    )

    assert len(result) == 4
    assert 2 not in result


def test_get_recommended_movies():
    movies = sample_movies()

    result = get_recommended_movies(movies, [1, 3])

    assert len(result) == 2
    assert result["movieId"].tolist() == [2, 4]


def test_recommend_movies():
    movies = sample_movies()

    result = recommend_movies(movies, 3, 4)

    assert len(result) == 4
    assert 3 not in result["movieId"].values
