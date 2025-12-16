# Quick Start Guide

## Installation Steps

1. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   ```

2. **Activate virtual environment**:
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

**Method 1 - Simple (Recommended):**
```bash
./run.sh
```

**Method 2 - Using venv activation:**
```bash
source venv/bin/activate
python3 book_app.py
# When done, type: deactivate
```

**Method 3 - Direct venv Python:**
```bash
venv/bin/python3 book_app.py
```

## First Time Usage

1. When you start the app, select **Option 1** to fetch book data
2. Choose a genre from the list (e.g., "fiction")
3. Wait for the data to be fetched (requires internet connection)
4. Once loaded, you can:
   - Filter books (Option 2)
   - Get random suggestions (Option 3)
   - View statistics (Option 4)
   - Browse all books (Option 5)

## Example Session

```
📚 Welcome to the Book Suggestion App! 📚
============================================================

📚 MAIN MENU
============================================================
1. Load/Fetch Book Data
2. Filter Books
3. Get Random Book Suggestion
4. View Statistics
5. View All Books
6. Exit
============================================================

Enter your choice (1-6): 1

📥 LOAD/FETCH BOOK DATA
============================================================
Available genres to fetch:
1. fiction
2. science
3. mystery
...
```

## Tips

- **First run**: Always start with Option 1 to fetch data
- **Offline use**: After first fetch, data is saved to `books_data.json` and can be loaded without internet
- **Filtering**: You can combine multiple filters (genre + year + popularity)
- **Random suggestions**: Works best with genre-specific filtering

## Troubleshooting

- **No internet**: Use previously saved data file if available
- **API errors**: Try a different genre or wait a few minutes
- **Empty results**: Adjust your filter criteria

