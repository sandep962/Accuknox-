import pandas as pd
import sqlite3

# Read CSV file
data = pd.read_csv("data/users.csv")

# Connect to SQLite database
conn = sqlite3.connect("users.db")

# Insert data into the database
data.to_sql("users", conn, if_exists="append", index=False)

conn.close()
