import hashlib
import secrets
import sqlite3
from database import connect_db

def get_users():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("select users.id, users.name, users.email, users.created_at from users")

    users = cursor.fetchall()

    connection.close()

    return users

def add_user(name,email,password):
    connection = connect_db()
    cursor = connection.cursor()

    salt, password_hash = hash_password(password)

    password = f"{salt}:{password_hash.hex()}"
        
    try:
        cursor.execute("""
        insert into users(name,email,password)
        values (?,?,?)
        """, (name,email,password))

        connection.commit()

    except sqlite3.IntegrityError:
        print("This email exists")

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


def hash_password(password):
    token = secrets.token_hex(16)
    hash = hashlib.pbkdf2_hmac('sha256', password.encode(), token.encode(), 100000)

    return token,hash

def verify_password(password, salt,stored_hash):
    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt.encode(),
        100000
    )
    if password_hash == bytes.fromhex(stored_hash):
        return True
    else:
        return False


def login_user(email,password):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        select * from users 
        where email = ?
        """, (email,))

        stored_password = cursor.fetchone()

        if stored_password is None:
            return False
        else:
            stored_password = stored_password[3]

            salt, stored_hash = stored_password.split(":")

            return verify_password(password,salt, stored_hash)
    finally:
        connection.close()

