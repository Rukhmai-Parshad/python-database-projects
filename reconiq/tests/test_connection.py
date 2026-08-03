from src.database.connection import get_connection

try:
    connection = get_connection()

    print("Connection Test Passed.")

    connection.close()

except Exception:
    print("Connection Test Failed.")