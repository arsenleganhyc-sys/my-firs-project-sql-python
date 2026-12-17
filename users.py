from database import connect_db

def get_users():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("select * from users")

    users = cursor.fetchall()

    connection.close()

    return users

def add_user(name,email,password):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
    insert into users(name,email,password)
    values (?,?,?)
    """, (name,email,password))

    connection.commit()
    connection.close()

def update_user(user_id,new_password):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
    update users
    set password = ?
    where id = ?
    """, (new_password,user_id))

    connection.commit()
    connection.close()

def delete_user(user_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
    delete from users
    where id = ?
    """, (user_id,))

    connection.commit()
    connection.close()

