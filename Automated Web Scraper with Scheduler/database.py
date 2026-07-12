import sqlite3

def create_table():
    connection = sqlite3.connect("scraper.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            author TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_quote(text, author):
    connection = sqlite3.connect("scraper.db")
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO quotes (text, author) VALUES (?, ?)",
        (text, author)
    )

    connection.commit()
    connection.close()