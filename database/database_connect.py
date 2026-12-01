import sqlite3
from pathlib import Path

#Projecy directory
PROJ_DIR = Path(__file__).resolve().parent.parent

DATABASE_DIR = PROJ_DIR / "data"
DATABASE_FILE = DATABASE_DIR / "power_data.db"

db_connection_sql = ""
db_connection_mongodb = ""
def connect_mongo(db_connection_mongodb):
    pass

def connect_sql(db_connection_sql):
    pass