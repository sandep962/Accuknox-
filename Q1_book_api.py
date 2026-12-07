import sqlite3
import requests

# 1. Call the API
url = "https://openlibrary.org/search.json"
params = {"q": "python", "limit": 20}
response = requests.get(url, params=params)
data = response.json()

# 2. Pull out title, author and year
books = []
for doc in data["docs"]:
    title = doc.get("title")
    authors = doc.get("author_name", ["Unknown"])
    author = authors[0]
    year = doc.get("first_publish_year")
    books.append((title, author, year))

# 3. Create the database and table
conn = sqlite3.connect("books.db")
cur = conn.cursor()
cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        year INTEGER
    )
""")

# 4. Insert the books
cur.executemany("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", books)
conn.commit()

# 5. Read them back and print
cur.execute("SELECT title, author, year FROM books")
for row in cur.fetchall():
    print(row)

conn.close()
