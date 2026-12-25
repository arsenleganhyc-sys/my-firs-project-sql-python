import sqlite3
from database import connect_db

def get_orders():
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("select * from orders")

        orders = cursor.fetchall()

        return orders

    except sqlite3.Error:
        print("sql error")
        return False

    finally:
        connection.close()


def create_order(user_id):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        insert into orders(user_id,created_at,status)
        values (?,DATE('now'),'pending')
        """, (user_id,))

        connection.commit()
        return True
    
    except sqlite3.IntegrityError:
        print("User dont found")
        connection.rollback()
        return False

    except sqlite3.Error:
        print("sql error")
        connection.rollback()
        return False

    finally:
        connection.close()

def add_order_item(order_id,product_id,quantity):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        if quantity <= 0:
            print("Invalid quantity")
            return False

        cursor.execute("""
        select products.id from products
        where products.id = ?
        """, (product_id,))

        product = cursor.fetchone()

        if product is None:
            print("Product not found")
            return False

        cursor.execute("""
        select stock from products
        where id = ?
        """, (product_id,))

        stock = cursor.fetchone()

        if quantity > stock[0]:
            print("not in stock")
            return False

        cursor.execute("""
        select orders.status from orders
        where id = ?
        """, (order_id,))

        order = cursor.fetchone()

        if order is None:
            print("order not found")
            return False

        if order[0] != "pending":
            print("order already completed")
            return False


        cursor.execute("""
            insert into order_items(order_id,product_id,quantity,price)
            values (?,?,?, (
                select price
                from products
                where id = ?
            ))
        """, (order_id,product_id,quantity,product_id))

        cursor.execute("""
        update products
        set stock = stock - ?
        where id = ?
        """, (quantity,product_id))

        connection.commit()
        return True

    except sqlite3.Error:
        connection.rollback()
        print("Database Error")
        return False

    finally:
        connection.close()


def get_order_details(order_id):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        select id,user_id,created_at,status from orders
        where id = ?
        """, (order_id,))

        order_info = cursor.fetchone()

        if order_info is None:
            connection.close()
            return None,None

        cursor.execute("""
        select order_items.product_id,products.name,order_items.quantity,order_items.price from order_items
        inner join products
            on order_items.product_id = products.id
        where order_items.order_id = ?
        """, (order_id,))

        order_items = cursor.fetchall()

        return order_info,order_items

    except sqlite3.Error:
        print("sql error")
        return False, None

    finally:
        connection.close()
    

def update_order_status(order_id, new_status):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        select id from orders
        where id = ?
        """, (order_id,))

        result = cursor.fetchone()

        if result is None:
            print("Order not found")
            return False

        if new_status != "pending" and new_status != "completed":
            print("invalid status")
            return False
        else:
            cursor.execute("""
            update orders
            set status = ?
            where id = ?
            """, (new_status,order_id))

        connection.commit()
        return True

    except sqlite3.Error:
        print("sql error")
        connection.rollback()
        return False

    finally:
        connection.close()


def get_order_total(order_id):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        select id from orders
        where id = ?
        """, (order_id,))

        result1 = cursor.fetchone()

        if result1 is None:
            return None

        cursor.execute("""
        select sum(price * quantity) from order_items
        where order_id = ?
        """, (order_id,))

        result = cursor.fetchone()

        if result[0] is None:
            return 0

        
        return result[0]

    except sqlite3.Error:
        print("sql error")
        return False
    
    finally:
        connection.close()
        