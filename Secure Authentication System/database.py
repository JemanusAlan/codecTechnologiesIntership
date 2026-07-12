import psycopg2


def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="auth_db",
        user="postgres",
        password="your_password"
    )


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(255) UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    connection.commit()
    cursor.close()
    connection.close()