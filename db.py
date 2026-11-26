import mysql.connector
from game_logic import *


DB_NAME = "schema.sql"

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="kodkod",
        database=DB_NAME,
    )

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS games (
                                   id INT PRIMARY KEY AUTO_INCREMENT,
                                   secret_code INT,
                                   attempts_used INT SET DEFAULT 0,
                                   status CHAR SET DEFAULT in_progress, 
                                    )
""")

def insert_game(secret_code:list[str]):
    valid_code = validate_guess(secret_code)
    if not valid_code:
        return None
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO games (valid_code) VALUES (%s)",
            secret_code,
        )
        conn.commit()
        new_id = cur.lastrowid
    finally:
        conn.close()
    return get_game(new_id)

def get_game(game_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur = conn.cursor()
        cur.execute(
            "SELECT id, secret_code, attempts_used, status FROM games WHERE id = %s",
                (game_id,),)
        return cur.fetchall()
    except mysql.connector.Error:
        return None
    finally:
        conn.close()

def update_game(game_id, attempts_used, status):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("""UPDATE games SET attempts_used = %s, status = %s WHERE id = %s""",
                    (attempts_used, status, game_id),
                    )
        conn.commit()
    finally:
        conn.close()
    return get_game(game_id)
