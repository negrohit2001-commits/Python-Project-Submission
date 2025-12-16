# Book Suggestion App - Main Entry Point
# This is the main file that runs the application

from user_interface import (
    display_menu, fetch_data_menu, filter_books_menu,
    random_suggestion_menu, view_statistics, view_all_books
)

def main():
    """Main function to run the app"""
    print("="*50)
    print("Welcome to Book Suggestion App!")
    print("="*50)
    
    while True:
        try:
            display_menu()
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                fetch_data_menu()
            elif choice == '2':
                filter_books_menu()
            elif choice == '3':
                random_suggestion_menu()
            elif choice == '4':
                view_statistics()
            elif choice == '5':
                view_all_books()
            elif choice == '6':
                print("\nThank you for using the app! Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Please try again.\n")

if __name__ == "__main__":
    main()
