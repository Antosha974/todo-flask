import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).with_name("todo.db")

def db_init():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute(
            "CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER DEFAULT 0)"
        )
        conn.commit()

def all_tasks(query: str = ""):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        if query:
            cur.execute("SELECT id, title, done FROM tasks WHERE title LIKE ? ORDER BY id DESC", (f"%{query}%",))
        else:
            cur.execute("SELECT id, title, done FROM tasks ORDER BY id DESC")
        return cur.fetchall()

def add_task(title: str):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        conn.commit()

def get_task(item_id: int):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, title, done FROM tasks WHERE id=?", (item_id,))
        return cur.fetchone()

def update_task(item_id: int, title: str):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("UPDATE tasks SET title=? WHERE id=?", (title, item_id))
        conn.commit()

def toggle_done(item_id: int):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("UPDATE tasks SET done = 1 - done WHERE id=?", (item_id,))
        conn.commit()

def delete_task(item_id: int):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id=?", (item_id,))
        conn.commit()