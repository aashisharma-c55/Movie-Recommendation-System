import pandas as pd
from src.search import search_movies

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

print(search_movies(movies_df,"Toy Story"))
print(search_movies(movies_df,"Toy"))
print(search_movies(movies_df,"Story"))
print(search_movies(movies_df,"Avat"))
print(search_movies(movies_df,"Iron Man"))