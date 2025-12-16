# Data Processing Module
# Handles Pandas operations and filtering

import pandas as pd
import random

# Global variable to store DataFrame
df = None

def load_dataframe(books):
    """Load books into pandas DataFrame"""
    global df
    try:
        df = pd.DataFrame(books)
        # Fill missing values
        df['year'] = df['year'].fillna(0)
        df['popularity'] = df['popularity'].fillna(0)
        df['ranking'] = df['ranking'].fillna(0)
        print(f"Loaded {len(df)} books into DataFrame")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

def get_dataframe():
    """Get the current DataFrame"""
    return df

def filter_by_genre(genre):
    """Filter books by genre"""
    if df is None:
        return None
    try:
        if 'genre' not in df.columns:
            return None
        filtered = df[df['genre'].str.lower() == genre.lower()]
        return filtered
    except Exception as e:
        print(f"Error filtering by genre: {e}")
        return None

def filter_by_year(dataframe, min_year, max_year):
    """Filter books by year range"""
    if dataframe is None:
        return None
    try:
        if 'year' not in dataframe.columns:
            return dataframe
        filtered = dataframe.copy()
        if min_year is not None:
            filtered = filtered[filtered['year'] >= min_year]
        if max_year is not None:
            filtered = filtered[filtered['year'] <= max_year]
        if min_year is not None and max_year is not None and min_year > max_year:
            print(f"Warning: Minimum year ({min_year}) is greater than maximum year ({max_year})")
        return filtered
    except Exception as e:
        print(f"Error filtering by year: {e}")
        return None

def filter_by_popularity(dataframe, min_pop, max_pop):
    """Filter books by popularity"""
    if dataframe is None:
        return None
    try:
        if 'popularity' not in dataframe.columns:
            return dataframe
        filtered = dataframe.copy()
        if min_pop is not None:
            filtered = filtered[filtered['popularity'] >= min_pop]
        if max_pop is not None:
            filtered = filtered[filtered['popularity'] <= max_pop]
        if min_pop is not None and max_pop is not None and min_pop > max_pop:
            print(f"Warning: Minimum popularity ({min_pop}) is greater than maximum popularity ({max_pop})")
        return filtered
    except Exception as e:
        print(f"Error filtering by popularity: {e}")
        return None

def filter_by_ranking(dataframe, min_rank, max_rank):
    """Filter books by ranking"""
    if dataframe is None:
        return None
    try:
        if 'ranking' not in dataframe.columns:
            return dataframe
        filtered = dataframe.copy()
        if min_rank is not None:
            filtered = filtered[filtered['ranking'] >= min_rank]
        if max_rank is not None:
            filtered = filtered[filtered['ranking'] <= max_rank]
        if min_rank is not None and max_rank is not None and min_rank > max_rank:
            print(f"Warning: Minimum ranking ({min_rank}) is greater than maximum ranking ({max_rank})")
        return filtered
    except Exception as e:
        print(f"Error filtering by ranking: {e}")
        return None

def get_random_book(filtered_df):
    """Get a random book from the filtered list"""
    if filtered_df is None or len(filtered_df) == 0:
        return None
    try:
        random_index = random.randint(0, len(filtered_df) - 1)
        book = filtered_df.iloc[random_index]
        return book.to_dict()
    except:
        return None

