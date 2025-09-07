import sqlite3

# Connect to database (creates file if it does not exist)
conn = sqlite3.connect("database.db")
print("✅ Database created successfully!")

# Create a table
conn.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll TEXT NOT NULL
);
''')

print("✅ Table created successfully!")

conn.close()
input("press enter to exit...")