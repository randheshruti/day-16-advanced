from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
import sqlite3
import logging

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key"

socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

DATABASE = "comments.db"

logging.basicConfig(level=logging.INFO)


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    conn = get_db_connection()
    comments = conn.execute(
        "SELECT * FROM comments ORDER BY id ASC"
    ).fetchall()
    conn.close()

    return render_template("index.html", comments=comments)


@socketio.on("add_comment")
def add_comment(data):
    try:
        username = str(data.get("username", "")).strip()
        message = str(data.get("message", "")).strip()

        if not username or not message:
            emit("comment_error", {
                "message": "Username and comment are required."
            })
            return

        conn = get_db_connection()

        cursor = conn.execute(
            "INSERT INTO comments (username, message) VALUES (?, ?)",
            (username, message)
        )

        comment_id = cursor.lastrowid
        conn.commit()
        conn.close()

        # Send event only after successful database insertion
        socketio.emit("new_comment", {
            "id": comment_id,
            "username": username,
            "message": message
        })

    except Exception:
        logging.exception("Comment insertion failed")
        emit("comment_error", {
            "message": "Unable to save comment. Please try again."
        })


@socketio.on("connect")
def handle_connect():
    logging.info("Client connected")


@socketio.on("disconnect")
def handle_disconnect():
    logging.info("Client disconnected")


if __name__ == "__main__":
    initialize_database()
    socketio.run(
        app,
        host="0.0.0.0",
        port=5000,
        allow_unsafe_werkzeug=True
    )