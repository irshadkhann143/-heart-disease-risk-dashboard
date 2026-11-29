
"""Database layer: SQLite connection, table creation and queries."""
import json
import os
import sqlite3
from contextlib import contextmanager
from dotenv import load_dotenv
load_dotenv()
DB_PATH = os.getenv("DB_PATH", "users.db")


@contextmanager
def get_connection():
   """Open a connection, commit on success, rollback on error, always close."""
   conn = sqlite3.connect(DB_PATH)
   conn.row_factory = sqlite3.Row
   try:
      yield conn
      conn.commit()
   except Exception:
      conn.rollback()
      raise
   finally:
      conn.close()
def init_db():
   """Create the tables if they do not exist yet."""
   with get_connection() as conn:
    conn.execute(
      """
      CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      full_name TEXT NOT NULL,
      username TEXT NOT NULL UNIQUE,
      email TEXT NOT NULL UNIQUE,
      password_hash BLOB NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
      )
      """
      )
    conn.execute(
      """
      CREATE TABLE IF NOT EXISTS predictions (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER NOT NULL,
      inputs TEXT NOT NULL,
      risk_score REAL NOT NULL,
      risk_level TEXT NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY (user_id) REFERENCES users (id)
        )
        """
    )
def create_user(full_name, username, email, password_hash):
   """Insert a new user. Returns (success, message)."""
   try:
      with get_connection() as conn:
       conn.execute(
           "INSERT INTO users (full_name, username, email, password_hash) "
            "VALUES (?, ?, ?, ?)",
            (full_name, username, email, password_hash),
        )
      return True, "Account created successfully."
   except sqlite3.IntegrityError:
        return False, "This username or email is already registered."
def get_user(identifier):
    """Find a user by username OR email (case-insensitive). Returns dict or None."""
    value = identifier.strip().lower()
    with get_connection() as conn:
      row = conn.execute(
        "SELECT * FROM users WHERE username = ? OR email = ?", (value, value)
        ).fetchone()
    return dict(row) if row else None
def save_prediction(user_id, inputs, risk_score, risk_level):
    """Store one prediction made by a user."""
    with get_connection() as conn:
      conn.execute(
         "INSERT INTO predictions (user_id, inputs, risk_score, risk_level) "
         "VALUES (?, ?, ?, ?)",
         (user_id, json.dumps(inputs), risk_score, risk_level),
        )
def get_predictions(user_id):
   """Return all predictions of a user, newest first."""
   with get_connection() as conn:
       rows = conn.execute(
          "SELECT id, inputs, risk_score, risk_level, created_at "
          "FROM predictions WHERE user_id = ? ORDER BY id DESC",
          (user_id,),
         ).fetchall()
   return [dict(row) for row in rows]