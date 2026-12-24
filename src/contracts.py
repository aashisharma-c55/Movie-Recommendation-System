"""
Shared data structures for the Movie Recommendation System.

This file defines the common format used by different modules.
"""

from typing import TypedDict, List


class Movie(TypedDict):
    movie_id: int
    title: str
    genres: List[str]


class Recommendation(TypedDict):
    movie_id: int
    title: str
    genres: List[str]
    score: float
