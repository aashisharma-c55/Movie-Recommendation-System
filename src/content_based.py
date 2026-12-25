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

def get_top_similar_indices(similarity_matrix,movie_index,top_n = 10):
  scores = similarity_matrix[movie_index]
  sorted_indices = np.argsort(scores)[::-1]
  sorted_indices = sorted_indices[sorted_indices != movie_index]
  return sorted_indices

def get_recommended_movies(movies_df,movie_indices):
  recommended_movies = movies_df.iloc[movie_indices]
  return recommended_movies

def recommend_movies(movies_df,movie_id,top_n = 10):
  movie_index = np.flatnonzero(movies_df["movie_id"].tonumpy() == movie_id)[0]
  genre_matrix = build_genre_matrix(movies_df)
  similarity_matrix = build_similarity_matrix(genre_matrix)
  top_indices = get_top_similar_indices(similarity_matrix,movie_index,top_n)
  return get_recommended_movies(movies_df,top_indices)