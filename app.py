"""A tiny bookshop."""

import os
import sqlite3

from flask import Flask, jsonify

DATABASE = "books.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]


@app.get("/books/<int:book_id>")
def show_book(book_id):
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute("SELECT title, price FROM books WHERE id = ?", (book_id,))
        return jsonify(cursor.fetchone())
