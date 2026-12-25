import sqlite3
from database import connect_db

def get_products():
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("select * from products")

        products = cursor.fetchall()

        return products
    
    except sqlite3.Error:
        print("sql error")
        connection.rollback()
        return False

    finally:
        connection.close()

def add_product(name,price,stock):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        if not name.strip():
            print("Name is empty")
            return False
        if price <= 0:
            print("Negative num")
            return False
        if stock < 0:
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

    try:
        if new_stock < 0:
            print("negative stock")
            return False

        cursor.execute("""
        select id from products
        where id = ?
        """, (product_id,))

        result = cursor.fetchone()

        if result is None:
            print("Product not found")
            return False

        cursor.execute("""
            update products
            set stock = ?
            where id = ?
        """, (new_stock, product_id))

        connection.commit()
        return True

    except sqlite3.Error:
        print("sql Error")
        connection.rollback()
        return False

    finally:
        connection.close()


def delete_product(product_id):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        select id from products
        where id = ?
        """, (product_id,))

        result = cursor.fetchone()

        if result is None:
            print("Product not found")
            return False
        
        cursor.execute("""
            delete from products
            where id = ?
        """, (product_id,))

        connection.commit()
        return True
    
    except sqlite3.Error:
        print("sql Error")
        connection.rollback()
        return False

    finally:
        connection.close()



