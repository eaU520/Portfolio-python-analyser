import sqlite3
from pathlib import Path
from analysis.analyser import power_calculation

#Projecy directory
PROJ_DIR = Path(__file__).resolve().parent.parent

DATABASE_DIR = PROJ_DIR / "data"
DATABASE_FILE = DATABASE_DIR / "current_voltage_data.db"

db_connection_sql = ""
db_connection_mongodb = ""
def connect_mongo(db_connection_mongodb):
    pass

def connect_sql(db_connection_sql):
    pass

def get_sql_connection():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_FILE)
    return connection

def create_sql_database():
    #Create the table if it doesn't exist
    connection = get_sql_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            current REAL NOT NULL,
            voltage REAL NOT NULL,
            power REAL NOT NULL
            )
        """)

        connection.commit()
    finally:
        connection.close()

def insert_measurement_data(rows):
    connection = get_sql_connection()
    try:
        cursor = connection.cursor()

        for row in rows:
            power = power_calculation(row["current"], row["voltage"])
            cursor.execute ("""
            INSERT INTO measurements (timestamp, current, voltage, power)
            VALUES (?, ?, ?, ?)
            """,
            (
                row["timestamp"],
                row["current"],
                row["voltage"],
                power,
            ),
            )
        connection.commit()
        return cursor.rowcount
    except Exception as e:
        connection.rollback()
        print(f"Error with adding rows: {e}. Rolling back changes.")
    finally:
        connection.close()