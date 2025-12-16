# Data Collection Module
# Handles fetching books from API and file operations

import requests
import json
import os

def fetch_books(genre):
    """Fetch books from Open Library API"""
    try:
        url = f"https://openlibrary.org/subjects/{genre}.json?limit=100"
        print(f"Fetching books for {genre}...")
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        books = []
        
        for work in data.get("works", []):
            # Get author name
            author = "Unknown"
            if work.get("authors"):
                author = work["authors"][0].get("name", "Unknown")
            
            # Get publication year
            year = work.get("first_publish_year")
            if not year:
                year = None
            
            book = {
                "title": work.get("title", "Unknown"),
                "author": author,
                "genre": genre,
                "year": year,
                "popularity": work.get("ratings_count", 0) or 0,
                "ranking": work.get("edition_count", 0) or 0
            }
            books.append(book)
        
        print(f"Found {len(books)} books!")
        return books
        
    except requests.exceptions.Timeout:
        print("\n⚠️  Connection timeout: The server took too long to respond.")
        print("   This might be due to:")
        print("   - Slow internet connection")
        print("   - Server being temporarily unavailable")
        print("   - Network issues")
        print("\n💡 Tip: Try again in a few moments, or use saved data if available.")
        return []
    except requests.exceptions.ConnectionError as e:
        print("\n⚠️  Connection error: Could not connect to the server.")
        print("   This might be due to:")
        print("   - No internet connection")
        print("   - Firewall blocking the connection")
        print("   - Server being down")
        print("\n💡 Tip: Check your internet connection or try again later.")
        if os.path.exists("books_data.json"):
            print("   You can load previously saved data instead.")
        return []
    except requests.exceptions.HTTPError as e:
        print(f"\n⚠️  HTTP error: {e}")
        print("   The server returned an error response.")
        print("\n💡 Tip: Try a different genre or try again later.")
        return []
    except requests.exceptions.RequestException as e:
        print(f"\n⚠️  Network error: Could not fetch books.")
        print(f"   Error details: {str(e)[:100]}")
        print("\n💡 Tip: Check your internet connection and try again.")
        if os.path.exists("books_data.json"):
            print("   You can load previously saved data instead.")
        return []
    except Exception as e:
        print(f"\n⚠️  Unexpected error: {e}")
        print("   Something went wrong while fetching data.")
        return []

def save_books(books, merge=True):
    """Save books to a JSON file
    
    Args:
        books: List of book dictionaries to save
        merge: If True, merge with existing data. If False, overwrite existing data.
    """
    try:
        existing_books = []
        if merge and os.path.exists("books_data.json"):
            existing_books = load_books() or []
        
        if merge and existing_books:
            # Merge new books with existing ones
            # Create a set of (title, author) tuples to avoid duplicates
            existing_set = {(book.get('title', ''), book.get('author', '')) for book in existing_books}
            new_books = [book for book in books 
                        if (book.get('title', ''), book.get('author', '')) not in existing_set]
            
            if new_books:
                all_books = existing_books + new_books
                print(f"Merged {len(new_books)} new books with {len(existing_books)} existing books")
            else:
                all_books = existing_books
                print(f"No new books to add. All {len(existing_books)} books already exist.")
        else:
            all_books = books
        
        with open("books_data.json", "w") as f:
            json.dump(all_books, f, indent=2)
        print(f"Data saved to books_data.json (Total: {len(all_books)} books)")
    except Exception as e:
        print(f"Error saving file: {e}")

def load_books():
    """Load books from JSON file"""
    try:
        if os.path.exists("books_data.json"):
            with open("books_data.json", "r") as f:
                books = json.load(f)
            print(f"Loaded {len(books)} books from file")
            return books
        else:
            print("No saved data found")
            return None
    except Exception as e:
        print(f"Error loading file: {e}")
        return None

