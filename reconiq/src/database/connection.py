import mysql.connector
from mysql.connector import Error

from src.config.config import (
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)


def get_connection():
    """
    Create and return a MySQL database connection.
    """

    try:

        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        if connection.is_connected():
            print("Database connected successfully.")

        return connection

    except Error as error:
        print(f"Database connection failed: {error}")
        raise