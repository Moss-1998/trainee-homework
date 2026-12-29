import sqlite3
from pathlib import Path

DB = Path(__file__).parent / "todos.db"


def init_db():
    with sqlite3.connect(DB) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL
            )
        """)


def add_todo(title):
    with sqlite3.connect(DB) as db:
        sql = "INSERT INTO todos (title) VALUES (?)"
        cursor = db.execute(sql, (title,))
        todo_id = cursor.lastrowid

    return {"id": todo_id, "title": title}


def list_todos():
    with sqlite3.connect(DB) as db:
        rows = db.execute("SELECT id, title FROM todos ORDER BY id")
        todos = []
        for todo_id, title in rows:
            todos.append({"id": todo_id, "title": title})

    return todos
