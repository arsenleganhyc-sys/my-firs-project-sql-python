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

    cursor.execute("""
    insert into products(name,price,stock)
    values (?,?,?)
    """, (name,price,stock))

    connection.commit()
    connection.close()

def update_product(product_id,new_stock):
    connection = connect_db()
    cursor = connection.cursor()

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