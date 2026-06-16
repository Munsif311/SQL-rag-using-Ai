import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()
DB_PATH = os.getenv("DB_PATH")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:", cursor.fetchall())

cursor.execute("PRAGMA table_info(chat_data);")
print("Columns:", cursor.fetchall())

cursor.execute("SELECT * FROM chat_data LIMIT 5;")
print("Sample rows:", cursor.fetchall())

conn.close()
