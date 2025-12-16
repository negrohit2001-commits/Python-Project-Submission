# User Interface Module
# Handles all menu displays and user interactions

import os
from data_collection import fetch_books, save_books, load_books
from data_processing import (
    load_dataframe, get_dataframe, filter_by_genre, 
    filter_by_year, filter_by_popularity, filter_by_ranking, get_random_book
)

def display_menu():
    """Display main menu"""
    print("\n" + "="*50)
    print("BOOK SUGGESTION APP")
    print("="*50)
    print("1. Load/Fetch Book Data")
    print("2. Filter Books")
    print("3. Get Random Book Suggestion")
    print("4. View Statistics")
    print("5. View All Books")
    print("6. Exit")
    print("="*50)

def fetch_data_menu():
    """Menu for fetching data"""
    print("\n" + "="*50)
    print("LOAD/FETCH BOOK DATA")
    print("="*50)
    
    # Check if data file exists
    if os.path.exists("books_data.json"):
        choice = input("Data file exists. Load from file? (y/n): ").lower()
        if choice == 'y':
            books_data = load_books()
            if books_data:
                load_dataframe(books_data)
            return
        else:
            print("Note: New data will be merged with existing data (duplicates will be skipped).")
    
    # Fetch new data
    print("\nSelect genre:")
    print("1. fiction")
    print("2. science")
    print("3. mystery")
    print("4. romance")
    print("5. fantasy")
    print("6. Enter custom genre")
    
    choice = input("Enter choice (1-6): ").strip()
    
    genre_map = {
        '1': 'fiction',
        '2': 'science',
        '3': 'mystery',
        '4': 'romance',
        '5': 'fantasy'
    }
    
    if choice in genre_map:
        genre = genre_map[choice]
    elif choice == '6':
        genre = input("Enter genre name: ").strip().lower()
        if not genre:
            print("Invalid genre")
            return
    else:
        print("Invalid choice, using fiction")
        genre = 'fiction'
    
    books_data = fetch_books(genre)
    if books_data:
        save_books(books_data, merge=True)  # Merge with existing data
        # Reload all books (including merged) into DataFrame
        all_books = load_books()
        if all_books:
            load_dataframe(all_books)

def filter_books_menu():
    """Menu for filtering books"""
    df = get_dataframe()
    
    if df is None:
        print("No data loaded. Please load data first.")
        return
    
    print("\n" + "="*50)
    print("FILTER BOOKS")
    print("="*50)
    
    # Get available genres
    if 'genre' in df.columns:
        genres = df['genre'].unique()
        print(f"\nAvailable genres: {', '.join(genres)}")
    
    genre = input("Enter genre (or press Enter to skip): ").strip()
    
    # Start with all books or filtered by genre
    if genre:
        filtered = filter_by_genre(genre)
        if filtered is None or len(filtered) == 0:
            print(f"No books found for genre: {genre}")
            return
    else:
        filtered = df.copy()
    
    # Filter by year
    print("\nFilter by year:")
    min_year_str = input("Minimum year (or Enter to skip): ").strip()
    max_year_str = input("Maximum year (or Enter to skip): ").strip()
    
    min_year = None
    max_year = None
    try:
        if min_year_str:
            min_year = int(min_year_str)
        if max_year_str:
            max_year = int(max_year_str)
    except ValueError:
        print("Invalid year input. Skipping year filter.")
    
    if filtered is not None:
        result = filter_by_year(filtered, min_year, max_year)
        if result is not None:
            filtered = result
        else:
            print("Error applying year filter. Skipping this filter.")
    
    # Filter by popularity
    print("\nFilter by popularity:")
    min_pop_str = input("Minimum popularity (or Enter to skip): ").strip()
    max_pop_str = input("Maximum popularity (or Enter to skip): ").strip()
    
    min_pop = None
    max_pop = None
    try:
        if min_pop_str:
            min_pop = int(min_pop_str)
        if max_pop_str:
            max_pop = int(max_pop_str)
    except ValueError:
        print("Invalid popularity input. Skipping popularity filter.")
    
    if filtered is not None:
        result = filter_by_popularity(filtered, min_pop, max_pop)
        if result is not None:
            filtered = result
        else:
            print("Error applying popularity filter. Skipping this filter.")
    
    # Filter by ranking
    print("\nFilter by ranking:")
    min_rank_str = input("Minimum ranking (or Enter to skip): ").strip()
    max_rank_str = input("Maximum ranking (or Enter to skip): ").strip()
    
    min_rank = None
    max_rank = None
    try:
        if min_rank_str:
            min_rank = int(min_rank_str)
        if max_rank_str:
            max_rank = int(max_rank_str)
    except ValueError:
        print("Invalid ranking input. Skipping ranking filter.")
    
    if filtered is not None:
        result = filter_by_ranking(filtered, min_rank, max_rank)
        if result is not None:
            filtered = result
        else:
            print("Error applying ranking filter. Skipping this filter.")
    
    # Display results
    if filtered is None or len(filtered) == 0:
        print("\nNo books match your criteria")
    else:
        print(f"\nFound {len(filtered)} books:")
        print("-"*50)
        for i, (idx, row) in enumerate(filtered.head(20).iterrows(), 1):
            print(f"\n{i}. {row['title']}")
            print(f"   Author: {row['author']}")
            print(f"   Genre: {row['genre']}")
            if row['year'] and row['year'] > 0:
                print(f"   Year: {int(row['year'])}")
            print(f"   Popularity: {row['popularity']}")
            print(f"   Ranking: {row['ranking']}")

def random_suggestion_menu():
    """Menu for random book suggestion"""
    df = get_dataframe()
    
    if df is None:
        print("No data loaded. Please load data first.")
        return
    
    print("\n" + "="*50)
    print("RANDOM BOOK SUGGESTION")
    print("="*50)
    
    # Get available genres
    if 'genre' in df.columns:
        genres = df['genre'].unique()
        print(f"\nAvailable genres: {', '.join(genres)}")
    
    genre = input("Enter genre (or Enter for any): ").strip()
    
    # Filter by genre if specified
    if genre:
        filtered = filter_by_genre(genre)
        if filtered is None or len(filtered) == 0:
            print(f"No books found for genre: {genre}")
            return
    else:
        filtered = df.copy()
    
    # Get random book
    book = get_random_book(filtered)
    if book:
        print("\n" + "="*50)
        print("YOUR RANDOM BOOK SUGGESTION:")
        print("="*50)
        print(f"\nTitle: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Genre: {book['genre']}")
        if book['year'] and book['year'] > 0:
            print(f"Year: {int(book['year'])}")
        print(f"Popularity: {book['popularity']}")
        print(f"Ranking: {book['ranking']}")
        print("="*50)
    else:
        print("No books available")

def view_statistics():
    """Display statistics about books"""
    df = get_dataframe()
    
    if df is None:
        print("No data loaded. Please load data first.")
        return
    
    print("\n" + "="*50)
    print("STATISTICS")
    print("="*50)
    
    try:
        print(f"\nTotal Books: {len(df)}")
        
        if 'genre' in df.columns:
            print("\nBooks by Genre:")
            genre_counts = df['genre'].value_counts()
            for genre, count in genre_counts.items():
                print(f"  {genre}: {count}")
        
        if 'year' in df.columns:
            avg_year = df['year'].mean()
            min_year = df['year'].min()
            max_year = df['year'].max()
            if avg_year > 0:
                print(f"\nPublication Year:")
                print(f"  Average: {int(avg_year)}")
                print(f"  Range: {int(min_year)} - {int(max_year)}")
        
        if 'popularity' in df.columns:
            avg_pop = df['popularity'].mean()
            print(f"\nAverage Popularity: {avg_pop:.2f}")
        
        if 'ranking' in df.columns:
            avg_rank = df['ranking'].mean()
            print(f"Average Ranking: {avg_rank:.2f}")
            
    except Exception as e:
        print(f"Error: {e}")

def view_all_books():
    """Display all books"""
    df = get_dataframe()
    
    if df is None:
        print("No data loaded. Please load data first.")
        return
    
    print("\n" + "="*50)
    print("ALL BOOKS")
    print("="*50)
    
    try:
        print(f"\nTotal books: {len(df)}")
        num = input("How many to display? (Enter for all): ").strip()
        
        if num:
            num = int(num)
            display_df = df.head(num)
        else:
            display_df = df
        
        print("-"*50)
        for i, (idx, row) in enumerate(display_df.iterrows(), 1):
            print(f"\n{i}. {row['title']}")
            print(f"   Author: {row['author']}")
            print(f"   Genre: {row['genre']}")
            if row['year'] and row['year'] > 0:
                print(f"   Year: {int(row['year'])}")
            print(f"   Popularity: {row['popularity']}")
            print(f"   Ranking: {row['ranking']}")
            
    except Exception as e:
        print(f"Error: {e}")

