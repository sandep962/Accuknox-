import sqlite3
import requests
url = "https://openlibrary.org/search.json"
params = {"q": "python", "limit": 20}
response = requests.get(url, params=params)
data = response.json()
books = []
for doc in data["docs"]:
    title = doc.get("title")
    authors = doc.get("author_name", ["Unknown"])
    author = authors[0]
    year = doc.get("first_publish_year")
    books.append((title, author, year))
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
cur.executemany("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", books)
conn.commit()
cur.execute("SELECT title, author, year FROM books")
for row in cur.fetchall():
    print(row)
conn.close()
