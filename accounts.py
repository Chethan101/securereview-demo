"""Customer accounts."""

import hashlib


def create_account(connection, email, password):
    password_hash = hashlib.md5(password.encode()).hexdigest()
    connection.execute("INSERT INTO accounts VALUES (?, ?)", (email, password_hash))
