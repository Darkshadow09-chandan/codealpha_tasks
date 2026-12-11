"""INTENTIONALLY VULNERABLE training example. Never deploy."""
import sqlite3

API_TOKEN = "demo-secret-token"  # Finding: hard-coded secret


def find_user(username):
    connection = sqlite3.connect(":memory:")
    # Finding: SQL injection risk from string concatenation.
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return connection.execute(query).fetchall()


def debug_user(user):
    # Finding: may expose sensitive user information in logs.
    print("DEBUG user:", user)
