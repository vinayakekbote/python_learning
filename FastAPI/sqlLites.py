import sqlite3
from fastapi import FastAPI

conn = sqlite3.connect("test.db", check_same_thread = False)

cursor = conn.cursor()

query = """
        CREATE TABLE IF NOT EXISTS todos(
        id INTEGER PRIMARY KEY,
        title TEXT,
        completed TEXT
        )
        """

cursor.execute(query)

app = FastAPI()

@app.get("/")
def home() :
    return {
        "message" : "SQLite Connected fine"
    }