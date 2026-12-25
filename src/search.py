import pandas as pd

def search_movies(movies_df,query):
  query = query.strip().lower()
  if(not query):
    return movies_df.iloc[0:0]
  titles = movies_df["title"].str.lower()
  exact_match = movies_df[titles == query]
  if not exact_match.empty:
    return exact_match
  partial_matches = movies_df[titles.str.contains(query,regex= False,na = False)]
  return partial_matches 