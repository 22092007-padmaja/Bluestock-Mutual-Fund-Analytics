
import sqlite3
from pathlib import Path

# Database location
db_path = Path("bluestock_mf.db")

# SQL schema location
schema_path = Path("sql/schema.sql")

# Connect to SQLite
connection = sqlite3.connect(db_path)

# Enable foreign key validation
connection.execute("PRAGMA foreign_keys = ON")

# Read SQL schema
with open(schema_path, "r", encoding="utf-8") as file:
    schema = file.read()

# Execute all CREATE TABLE statements
connection.executescript(schema)

connection.commit()

# Display created tables
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

print("DATABASE CREATED SUCCESSFULLY!")
print("\nTables:")

for table in cursor.fetchall():
    print(table[0])

connection.close()
