import pandas as pd
import sqlite3
from database import create_table, insert_users, display_users

def load_data():
    data = pd.read_csv("data.csv")
    # return data
# d = load_data()
    record = []

    for row in data.itertuples(index = False, name = None):
        record.append(row)
    return record
# print(d)

def main():
    try:
        create_table()
        
        record = load_data()
        
        insert_users(record)
        
        display_users()
        
        print("User data stored successfully.")
    except FileNotFoundError as error:
        print(f"File not found : {error}")
    except pd.errors.EmptyDataError as error:
            print(f"CSV file is empty : {error}")
    except pd.errors.ParserError as error:
            print(f"CSV parsing error : {error}")
    except sqlite3.Error as error:
        print(f"Database error: {error}")
        

if __name__ == "__main__":
    main()
    