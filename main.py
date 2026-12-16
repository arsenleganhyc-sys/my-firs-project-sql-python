import sqlite3

connection = sqlite3.connect("store.db")
cursor = connection.cursor()

connection.execute("PRAGMA foreign_keys = ON")


cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())

connection.commit()





