import sqlite3

connection = sqlite3.connect("store.db")
cursor = connection.cursor()

connection.execute("PRAGMA foreign_keys = ON")

cursor.execute ("""
    create table if not exists order_items (
    id integer primary key autoincrement,
    order_id integer,
    product_id integer,
    quantity integer,
    price real,
    foreign key (order_id) references orders(id),
    foreign key (product_id) references products(id)
)
""")

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())

connection.commit()
connection.close()

