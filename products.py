import sqlite3
from database import connect_db

def get_products():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("select * from products")

    products = cursor.fetchall()

    connection.close()

    return products

def add_product(name,price,stock):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        if not name.strip():
            connection.close()
            print("Name is None")
            return False
        if price <= 0:
            connection.close()
            print("Negative num")
            return False
        if stock < 0:
            connection.close()
            print("Negative num")
            return False
        
        cursor.execute("""
        insert into products(name,price,stock)
        values (?,?,?)
        """, (name,price,stock))

        connection.commit()
        return True

    except sqlite3.Error:
        connection.rollback()
        print("Database Error")
        return False

    finally:
        connection.close()

def update_product(product_id,new_stock):
    connection = connect_db()
    cursor = connection.cursor()

    if new_stock < 0:
        connection.close()
        print("negative stock")
        return

    cursor.execute("""
        update products
        set stock = ?
        where id = ?
    """, (new_stock, product_id))

    connection.commit()
    connection.close()

def delete_product(product_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        delete from products
        where id = ?
    """, (product_id,))

    connection.commit()
    connection.close()


