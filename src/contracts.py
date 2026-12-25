"""
Final Data structures for Movie Recommendation System.
"""

from typing import TypedDict, List


class Movie(TypedDict):
    movieId: int
    title: str
    genres: List[str]


class MovieRating(TypedDict):
    movieId: int
    avg_rating: float
    rating_count: int


class Recommendation(TypedDict):
    movie_id: int
    title: str
    genres: List[str]
    score: float
