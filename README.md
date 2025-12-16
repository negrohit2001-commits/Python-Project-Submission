# 📚 Book Suggestion App

A Python application that helps users discover books based on their preferences. This app uses API data collection, Pandas for data processing, and provides an interactive menu for filtering and getting book suggestions.

**Main File**: `book_app.py` - Main entry point that runs the application.

## 🎯 Project Overview

The Book Suggestion App is a command-line application that:
- Fetches book data from the Open Library API
- Allows users to filter books by genre, publication year, popularity, and ranking
- Provides random book suggestions based on selected criteria
- Displays statistics about the book collection
- Handles errors gracefully with informative messages

## ✨ Features

### 1. Data Collection
- **API Integration**: Fetches book data from the Open Library API
- **Multiple Genres**: Supports fetching books from various genres (fiction, science, mystery, romance, fantasy, history, biography, and custom genres)
- **Data Persistence**: Saves fetched data to a JSON file for offline use
- **Error Handling**: Robust network error handling with informative messages

### 2. Data Processing
- **Pandas Integration**: Uses Pandas for efficient data manipulation and analysis
- **Data Cleaning**: Automatically cleans and processes data (handles missing values, duplicates, data type conversions)
- **Filtering Capabilities**: Filter books by:
  - Genre
  - Publication year (range)
  - Popularity (ratings count)
  - Ranking (edition count)

### 3. User Interaction
- **Interactive Menu**: Clean command-line interface with easy navigation
- **Filtered Book Lists**: View books matching specific criteria
- **Random Book Suggestions**: Get random book recommendations from selected genres
- **Statistics View**: See comprehensive statistics about the book collection
- **Book Browsing**: View all books with detailed information

### 4. Error Handling
- Network error handling (timeouts, connection errors)
- Invalid input validation
- Data processing error management
- File I/O error handling
- Graceful error messages that guide users

### 5. Code Quality
- Well-documented code with docstrings
- Modular design (separate modules for data collection, processing, and UI)
- Clean code following Python best practices
- Type hints for better code clarity
- Comprehensive comments explaining functionality

## 🛠️ Software and Libraries Used

### Python Version
- Python 3.8 or higher

### Required Libraries
- **pandas** (>=2.0.0): Data manipulation and analysis
- **numpy** (>=1.24.0): Numerical operations (dependency of pandas)
- **requests** (>=2.31.0): HTTP library for API calls

### API Used
- **Open Library API**: Free, open-source API providing book data
  - Base URL: `https://openlibrary.org`
  - No API key required
  - Documentation: https://openlibrary.org/developers/api

## 📦 Installation

1. **Clone or download this repository**

2. **Create and activate a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   **Note**: On modern Linux systems (Debian/Ubuntu), you must use a virtual environment to avoid "externally-managed-environment" errors.

4. **Ensure you have an active internet connection** (for initial data fetching)

## 🚀 How to Run

1. **Activate the virtual environment** (if not already activated):
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Run the main application**:
   ```bash
   python book_app.py
   ```

3. **Follow the on-screen menu**:
   - First, select option 1 to load or fetch book data
   - Then explore other features like filtering, random suggestions, etc.

**Note**: Make sure the virtual environment is activated before running the app!

## 📖 Usage Guide

### Main Menu Options

1. **Load/Fetch Book Data**
   - Fetch new data from the API
   - Load existing data from `books_data.json` file
   - Choose from predefined genres or enter a custom genre

2. **Filter Books**
   - Filter by genre, publication year, popularity, or ranking
   - Apply multiple filters simultaneously
   - View filtered results

3. **Get Random Book Suggestion**
   - Get a random book from a specific genre
   - Or get a random book from all available books
   - Displays detailed book information

4. **View Statistics**
   - See total number of books
   - View distribution by genre
   - Check average publication year and range
   - View average popularity and ranking

5. **View All Books**
   - Browse all loaded books
   - Option to limit the number of books displayed

6. **Exit**
   - Safely exit the application

### Example Workflow

```
1. Activate virtual environment: source venv/bin/activate
2. Start the app: python book_app.py
3. Select option 1 to fetch book data
4. Choose a genre (e.g., "fiction")
5. Wait for data to be fetched and saved
6. Select option 3 to get a random book suggestion
7. Choose the same genre or leave blank for any genre
8. View your random book recommendation!
```

## 📁 Project Structure

```
project/
│
├── book_app.py              # Main entry point
├── data_collection.py       # API integration and file operations
├── data_processing.py       # Pandas operations and filtering
├── user_interface.py        # Menu system and user interaction
├── requirements.txt         # Python dependencies
├── README.md                # This file
├── QUICK_START.md           # Quick start guide
├── .gitignore               # Git ignore file
├── venv/                    # Virtual environment (created during setup)
└── books_data.json         # Generated data file (created after first fetch)
```

## 🔍 Code Structure

The project is organized into separate modules:

### `book_app.py`
Main entry point that runs the application and coordinates between modules.

### `data_collection.py`
Handles data fetching and file operations:
- `fetch_books()` - Gets books from Open Library API
- `save_books()` - Saves data to JSON file
- `load_books()` - Loads data from JSON file

### `data_processing.py`
Handles Pandas operations and filtering:
- `load_dataframe()` - Converts data to Pandas DataFrame
- `filter_by_genre()` - Filter by genre
- `filter_by_year()` - Filter by publication year
- `filter_by_popularity()` - Filter by popularity
- `filter_by_ranking()` - Filter by ranking
- `get_random_book()` - Get random book suggestion

### `user_interface.py`
Handles all user interactions and menu displays:
- `display_menu()` - Shows main menu
- `fetch_data_menu()` - Menu for loading/fetching data
- `filter_books_menu()` - Menu for filtering books
- `random_suggestion_menu()` - Menu for random suggestions
- `view_statistics()` - Display statistics
- `view_all_books()` - Display all books

## 🎨 Features in Detail

### Data Collection Features
- Fetches up to 100 books per genre
- Extracts: title, author, genre, publication year, popularity, ranking
- Saves data locally for offline access
- Handles API rate limiting with delays

### Filtering Features
- **Genre Filter**: Filter by specific book genres
- **Year Range**: Filter books published between specific years
- **Popularity Filter**: Filter by minimum/maximum ratings count
- **Ranking Filter**: Filter by edition count (indicator of popularity)
- **Combined Filters**: Apply multiple filters simultaneously

### Random Suggestion Feature
- True random selection using Pandas sampling
- Genre-specific or genre-agnostic suggestions
- Displays complete book details

## ⚠️ Error Handling

The application handles various error scenarios:

- **Network Errors**: Connection timeouts, network failures
- **API Errors**: HTTP errors, invalid responses
- **Input Validation**: Invalid user inputs, wrong data types
- **File Errors**: Missing files, permission issues
- **Data Errors**: Empty datasets, missing fields

All errors display user-friendly messages and allow the application to continue running.

## 📝 Data Format

Books are stored with the following structure:
```json
{
  "title": "Book Title",
  "author": "Author Name",
  "genre": "fiction",
  "publication_year": 2020,
  "popularity": 150,
  "ranking": 5,
  "ratings_average": 4.5
}
```

## 🧪 Testing the Application

1. **Test Data Fetching**:
   - Run the app and select option 1
   - Choose a genre and verify data is fetched
   - Check that `books_data.json` is created

2. **Test Filtering**:
   - Load data first
   - Try filtering by different criteria
   - Verify results match filters

3. **Test Random Suggestions**:
   - Get multiple random suggestions
   - Verify they're different each time
   - Test with specific genres

4. **Test Error Handling**:
   - Try invalid inputs
   - Test with no internet (after initial data fetch)
   - Try filtering with no data loaded

## 🎓 Learning Outcomes

This project demonstrates:
- API integration and HTTP requests
- Data processing with Pandas
- Object-oriented programming
- Error handling and validation
- User interface design
- Code organization and modularity
- Documentation and code comments

## 🤝 Contributing

This is a final project submission. However, suggestions for improvements are welcome!

## 📄 License

This project is created for educational purposes as part of a Python course final project.

## 👨‍💻 Author

Created as part of the Python course final project.

## 🙏 Acknowledgments

- Open Library API for providing free book data
- Python community for excellent libraries (pandas, requests)

---

**Note**: Make sure you have an active internet connection for the initial data fetch. After the first fetch, the data is saved locally and can be used offline.

**Happy Reading! 📚✨**

