
import pandas as pd

from src.search import search_movies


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


def test_exact_search():
    result = search_movies(sample_movies(), "Toy Story")

    assert len(result) == 1
    assert result.iloc[0]["title"] == "Toy Story"


def test_partial_search():
    result = search_movies(sample_movies(), "Toy")

    assert len(result) == 2


def test_word_search():
    result = search_movies(sample_movies(), "Story")

    assert len(result) == 2


def test_case_insensitive_search():
    result = search_movies(sample_movies(), "avat")

    assert len(result) == 1
    assert result.iloc[0]["title"] == "Avatar"


def test_no_matching_movie():
    result = search_movies(sample_movies(), "Iron Man")

    assert result.empty
