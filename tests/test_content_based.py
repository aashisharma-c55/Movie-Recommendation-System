import pandas as pd
from src.content_based import build_genre_matrix,build_similarity_matrix,get_top_similar_indices,get_recommended_movies

movies_df = pd.DataFrame({
  "movie_id":[1,2,3,4,5],
  "title":["Avatar","Jumanji","Toy Story","Toy Story 2","Spiderman"],
  "genres":[
    ["action","adventure","sci-fi"],
    ["adventure","fantasy"],
    ["animation","comedy"],
    ["animation","comedy"],
    ["action","adventure"]]
})

print("Genre Matrix:-")
genre_matrix = build_genre_matrix(movies_df)
print(genre_matrix)
print("Shape ->",genre_matrix.shape)

print("\nSimilarity Matrix:-")
similarity_matrix = build_similarity_matrix(genre_matrix)
print(similarity_matrix)
print("Shape ->",similarity_matrix.shape)

print("\nTop Movie Recommended Index:-")
top_indices = get_top_similar_indices(similarity_matrix,2,4)
print(top_indices)

print("\n Recommended Movies are:-")
recommended_movies = get_recommended_movies(movies_df,top_indices)
print(recommended_movies)

print("\nRecommend using all in one function:-")
recommended_movies = recommended_movies(movies_df,2,4)
print(recommended_movies)