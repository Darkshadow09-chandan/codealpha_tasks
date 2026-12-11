"""Safer illustrative patterns; not a complete authentication system."""
import os
import sqlite3
import logging

logger = logging.getLogger(__name__)


def find_user(connection: sqlite3.Connection, username: str):
    # Parameterized query keeps input separate from SQL syntax.
    return connection.execute(
        "SELECT id, username FROM users WHERE username = ?",
        (username,),
    ).fetchone()


def load_api_token():
    token = os.environ.get("APP_API_TOKEN")
    if not token:
        raise RuntimeError("APP_API_TOKEN is not configured")
    return token


def log_authentication_failure(username: str):
    # Avoid logging passwords, tokens, session IDs, or full user records.
    logger.warning("Authentication failed for username=%r", username[:64])
