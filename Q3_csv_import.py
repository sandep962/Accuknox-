import pandas as pd
import sqlite3
data = pd.read_csv("data/users.csv")
conn = sqlite3.connect("users.db")
data.to_sql("users", conn, if_exists="append", index=False)
conn.close()
