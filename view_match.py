import sqlite3

conn = sqlite3.connect("cricket.db")
cur = conn.cursor()

cur.execute("SELECT * FROM match")

for row in cur.fetchall():
    print(row)

conn.close()