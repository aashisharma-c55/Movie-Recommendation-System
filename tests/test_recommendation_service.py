import pandas as pd

from src.recommendation_service import (
    search_movies,
    get_movies_by_genre,
    get_top_rated_movies,
    get_similar_movies_by_id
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

def test_get_similar_movies_by_id():
    result = get_similar_movies_by_id(
        1, sample_movies(), limit=2
    )

    assert len(result) == 2
    assert 1 not in result["movieId"].values

def test_empty_search():
    result = search_movies("", sample_movies())
    assert result.empty


def test_invalid_movie_id():
    result = get_similar_movies_by_id(
        999999, sample_movies()
    )
    assert result.empty


def test_invalid_genre():
    result = get_movies_by_genre(
        "superhero", sample_movies()
    )
    assert result.empty


def test_empty_movies_dataset():
    empty_movies = sample_movies().iloc[0:0]

    result = search_movies("Toy Story", empty_movies)

    assert result.empty


def test_empty_ratings_dataset():
    empty_ratings = sample_ratings().iloc[0:0]

    result = get_top_rated_movies(
        empty_ratings, sample_movies()
    )

    assert result.empty


def test_empty_genre():
    result = get_movies_by_genre(
        "", sample_movies()
    )

    assert result.empty

