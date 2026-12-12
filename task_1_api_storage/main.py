from fetch_data import fetch_books
from database import create_table, insert_books, display_books
import requests
import sqlite3


def main():
    try:
        create_table()

        records = fetch_books()
        print("Books fetched from API:", len(records))

        insert_books(records)
        
        display_books()

        print("Books stored successfully.")
    except requests.exceptions.RequestException as error:
        # Print API error message
        print(f"API error: {error}")

    except sqlite3.Error as error:
        # Print database error message
        print(f"Database error: {error}")

if __name__ == "__main__":
    main()