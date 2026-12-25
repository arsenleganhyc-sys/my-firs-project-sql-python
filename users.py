import hashlib
import secrets
import hmac
import sqlite3
from database import connect_db

def get_users():
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("select users.id, users.name, users.email, users.created_at from users")

        users = cursor.fetchall()

        return users
    except sqlite3.Error:
        print("sql error")
        return False

    finally:
        connection.close()

def add_user(name,email,password):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        if not name.strip():
            print("Name is empty")
            return False
        if not email.strip():
            print("Email is empty")
            return False
        if not password.strip():
            print("Password is empty")
            return False

        salt, password_hash = hash_password(password)

        password = f"{salt}:{password_hash.hex()}"
        
    
        cursor.execute("""
        insert into users(name,email,password)
        values (?,?,?)
        """, (name,email,password))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        connection.rollback()
        print("This email exists")
        return False

    except sqlite3.Error:
        print("sql error")
        connection.rollback()
        return False

    finally:
        connection.close()

def update_user(user_id,new_password):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        if not new_password.strip():
            print("New password is empty")
            return False

        cursor.execute("""
        select id from users
        where id = ?
        """, (user_id,))

        result = cursor.fetchone()

        if result is None:
            print("User not found")
            return False

        salt, password_hash = hash_password(new_password)

        new_password = f"{salt}:{password_hash.hex()}"

        cursor.execute("""
        update users
        set password = ?
        where id = ?
        """, (new_password,user_id))

        connection.commit()
        return True
    
    except sqlite3.Error:
        print("sql Error")
        connection.rollback()
        return False
    
    finally:
        connection.close()

def delete_user(user_id):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        select id from users
        where id = ?
        """, (user_id,))

        result = cursor.fetchone()

        if result is None:
            print("User not found")
            return False

        cursor.execute("""
        delete from users
        where id = ?
        """, (user_id,))

        connection.commit()
        return True
        
    except sqlite3.Error:
        print("sql Error")
        connection.rollback()
        return False

    finally:
        connection.close()


def hash_password(password):
    token = secrets.token_hex(16)
    hash_password = hashlib.pbkdf2_hmac('sha256', password.encode(), token.encode(), 100000)

    return token,hash_password

def verify_password(password, salt,stored_hash):
    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt.encode(),
        100000
    )
    return hmac.compare_digest(password_hash, bytes.fromhex(stored_hash))


def login_user(email,password):
    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
        select password from users 
        where email = ?
        """, (email,))

        stored_password = cursor.fetchone()

        if stored_password is None:
            return False
        else:
            stored_password = stored_password[0]

            if ":" not in stored_password:
                return False

            salt, stored_hash = stored_password.split(":")

            return verify_password(password,salt, stored_hash)

    except ValueError:
        print("Invalid stored password")
        return False
    
    finally:
        connection.close()

