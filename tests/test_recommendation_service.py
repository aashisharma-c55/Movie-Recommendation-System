import pandas as pd

from src.recommendation_service import (
    search_movies,
    get_movies_by_genre,
    get_top_rated_movies
)


def sample_movies():
    return pd.DataFrame({
        "movieId": [1, 2, 3],
        "title": ["Toy Story", "Jumanji", "Grumpier Old Men"],
        "genres": [
            ["animation", "comedy"],
            ["adventure", "fantasy"],
            ["comedy", "romance"]
        ]
    })


def sample_ratings():
    return pd.DataFrame({
        "movieId": [1, 2, 3],
        "avg_rating": [4.5, 3.8, 4.2],
        "rating_count": [100, 50, 20]
    })


def test_search_movies():
    result = search_movies("toy", sample_movies())
    assert len(result) == 1
    assert result.iloc[0]["title"] == "Toy Story"


def test_get_movies_by_genre():
    result = get_movies_by_genre("comedy", sample_movies())
    assert len(result) == 2


def test_get_top_rated_movies():
    result = get_top_rated_movies(
        sample_ratings(), sample_movies()
    )
    assert result.iloc[0]["movieId"] == 1
