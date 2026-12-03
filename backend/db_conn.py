import os
from langchain_community.utilities import SQLDatabase

# Get absolute path to the database file relative to script directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db_path = os.path.join(BASE_DIR, "Chinook.db")
print("Connecting to:", db_path)

if not os.path.exists(db_path):
    raise FileNotFoundError(db_path)
db = SQLDatabase.from_uri(f"sqlite:///{db_path}?mode=ro")

# Verify available tables
print("Tables in DB:", db.get_usable_table_names())