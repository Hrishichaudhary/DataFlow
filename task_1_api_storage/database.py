import sqlite3

def create_table():
    connection = sqlite3.connect("inventory.db")


    print("Database connected successfully.")

    cursor = connection.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title text NOT NULL,
        author varchar,
        publication_year integer,
        UNIQUE(title, author, publication_year)
    );
    """

    cursor.execute(query)
    
    connection.commit()
    connection.close()

def insert_books(records):
    
    connection = sqlite3.connect("inventory.db")
    cursor = connection.cursor()
    
    insert_query = """
    INSERT OR IGNORE INTO books ("title", "author", "publication_year")
    VALUES (?, ?, ?);
    """

    cursor.executemany(insert_query, records)
    connection.commit()
    connection.close()
    
def display_books():
    connection = sqlite3.connect("inventory.db")
    cursor = connection.cursor()

    select_query = """ SELECT * FROM books
    """

    cursor.execute(select_query)

    records = cursor.fetchall()
    print("Total books in database:", len(records))
    

    for record in records:
        # Print each record
        print(record)

    connection.close()