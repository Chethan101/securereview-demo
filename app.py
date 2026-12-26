"""A tiny bookshop."""

import os
import sqlite3
import subprocess

from flask import Flask, jsonify, request

from accounts import create_account

DATABASE = "books.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "bookshop-secret")


@app.get("/books/<int:book_id>")
def show_book(book_id):
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute("SELECT title, price FROM books WHERE id = ?", (book_id,))
        return jsonify(cursor.fetchone())


@app.get("/search")
def search():
    title = request.args["title"]
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute(f"SELECT title, price FROM books WHERE title LIKE '%{title}%'")
        return jsonify(cursor.fetchall())


@app.post("/covers")
def resize_cover():
    name = request.form["name"]
    subprocess.run(f"convert covers/{name} -resize 200x300 covers/small-{name}", shell=True)
    return "", 204


@app.post("/accounts")
def sign_up():
    with sqlite3.connect(DATABASE) as connection:
        create_account(connection, request.form["email"], request.form["password"])
    return "", 201
