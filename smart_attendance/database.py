import mysql.connector
from mysql.connector import Error
from werkzeug.security import generate_password_hash
from config import Config



def get_connection(with_db=True):
    cfg = dict(
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        ssl_ca=Config.DB_SSL_CA,
        ssl_verify_cert=True
    )

    if with_db:
        cfg["database"] = Config.DB_NAME

    try:
        return mysql.connector.connect(**cfg)
    except Error as e:
        raise RuntimeError(f"Cannot connect to MySQL: {e}")




# def get_connection(with_db=True):
#     cfg = dict(host=Config.DB_HOST, user=Config.DB_USER, password=Config.DB_PASSWORD)
#     if with_db:
#         cfg["database"] = Config.DB_NAME
#     try:
#         return mysql.connector.connect(**cfg)
#     except Error as e:
#         raise RuntimeError(
#             f"Cannot connect to MySQL ({e}). Check: 1) MySQL is running, "
#             "2) DB_USER / DB_PASSWORD in your .env file are correct, "
#             "3) you ran 'python init_db.py' once.")
def query(sql, params=(), one=False, commit=False):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        if commit:
             conn.commit()
             return cur.lastrowid
        return cur.fetchone() if one else cur.fetchall()
    finally:
         conn.close()
def executemany(sql, rows):
     conn = get_connection()
     try:
         cur = conn.cursor()
         cur.executemany(sql, rows)
         conn.commit()
     except Error:
         conn.rollback()
         raise
     finally:
         conn.close()
def add_person(role, username, password, table, cols, vals):
     """Create a login (users row) and its profile row together."""
     conn = get_connection()
     try:
         cur = conn.cursor()
         cur.execute("INSERT INTO users(username,password_hash,role) VALUES(%s,%s,%s)",
                     (username, generate_password_hash(password), role))
         marks = ",".join(["%s"] * len(cols))
         cur.execute(f"INSERT INTO {table}(user_id,{','.join(cols)}) VALUES(%s,{marks})",
                     (cur.lastrowid, *vals))
         conn.commit()
     except Error:
         conn.rollback()
         raise
     finally:
         conn.close()




# import os
# import psycopg2
# import psycopg2.extras
# from werkzeug.security import generate_password_hash

# def get_connection():
#     DATABASE_URL = os.environ.get("DATABASE_URL")
#     if not DATABASE_URL:
#         raise RuntimeError("DATABASE_URL not set in Render Environment")
#     return psycopg2.connect(DATABASE_URL)

# def query(sql, params=(), one=False, commit=False):
#     conn = get_connection()
#     try:
#         cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
#         cur.execute(sql, params)
#         if commit:
#             conn.commit()
#             # insert wali query ke liye id nikalna
#             try:
#                 row = cur.fetchone()
#                 if row and "id" in row:
#                     return row["id"]
#             except:
#                 pass
#             return cur.rowcount
#         return cur.fetchone() if one else cur.fetchall()
#     finally:
#         conn.close()
