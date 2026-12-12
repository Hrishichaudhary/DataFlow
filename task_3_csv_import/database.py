import sqlite3

def create_table():
    connection = sqlite3.connect("data_csv.db")
    print("Database Connected Successfully!")
    
    cursor = connection.cursor()
    
    users = """
    
    CREATE TABLE IF NOT EXISTS users(
        id integer PRIMARY KEY,
        name text NOT NULL,
        email text NOT NULL,
        UNIQUE(email)
    );
    """
    cursor.execute(users)
    connection.commit()
    connection.close()
    
def insert_users(users_data):
    
    connection = sqlite3.connect("data_csv.db")
    cursor = connection.cursor()
    
    insert_user_data = """
    INSERT OR IGNORE INTO users("name", "email")
    VALUES(?, ?);
    """
    cursor.executemany(insert_user_data, users_data)
    connection.commit()
    connection.close()
    
    
def display_users():
    
    connection = sqlite3.connect("data_csv.db")
    cursor = connection.cursor()
    
    display_data = """
    SELECT * FROM users;
    """
    cursor.execute(display_data)
    
    records = cursor.fetchall()
    print("Total users in database:", len(records))
    
    for data in records:
        print(data)
    connection.close()
        