import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_movies():
    file_path = DATA_DIR / "movies.csv"
    if not file_path.exists():
        raise FileNotFoundError(f"Movies file not found: {file_path}")
    movies_df = pd.read_csv(file_path)
    return movies_df

def load_ratings():
    file_path = DATA_DIR / "ratings.csv"
    if not file_path.exists():
        raise FileNotFoundError(f"Ratings file not found: {file_path}")
    ratings_df = pd.read_csv(file_path)
    return ratings_df

def load_processed_movies():
    file_path = DATA_DIR / "processed_movies.csv"
    if not file_path.exists():
        raise FileNotFoundError(f"Processed movies file not found: {file_path}")
    movies_df = pd.read_csv(file_path)
    movies_df["genres"] = movies_df["genres"].apply(
        lambda x: [genre.lower() for genre in x.split("|")]
    )
    return movies_df


def load_processed_ratings():
    file_path = DATA_DIR / "processed_ratings.csv"
    if not file_path.exists():
        raise FileNotFoundError(f"Processed ratings file not found: {file_path}")
    ratings_df = pd.read_csv(file_path)
    return ratings_df