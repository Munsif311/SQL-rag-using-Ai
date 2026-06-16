import os
import sqlite3
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
DB_PATH = os.getenv("DB_PATH")  # Example: "my_database.db"

# Connect to SQLite database (creates file if not exists)
conn = sqlite3.connect(DB_PATH)

# Load Excel file
df = pd.read_excel("Financial_Sample_Extended.xlsx")   # change file name

# Upload to SQLite (create new table or append)
df.to_sql("chat_data", conn, if_exists="replace", index=False)

conn.close()
print("Excel dataset uploaded successfully into SQLite!")
