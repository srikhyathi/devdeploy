import os
import time
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, jsonify, request

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")


def get_connection():
    """Open a new PostgreSQL connection using DATABASE_URL."""
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL environment variable is not set")
    return psycopg2.connect(DATABASE_URL)


def init_db(max_retries=10, delay=2):
    """Create the notes table on startup, retrying if Postgres is not ready yet."""
    for attempt in range(1, max_retries + 1):
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        CREATE TABLE IF NOT EXISTS notes (
                            id SERIAL PRIMARY KEY,
                            title VARCHAR(255) NOT NULL,
                            content TEXT NOT NULL,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        );
                        """
                    )
                conn.commit()
            print("Database initialized successfully.", flush=True)
            return
        except psycopg2.OperationalError as exc:
            print(
                f"Database not ready (attempt {attempt}/{max_retries}): {exc}",
                flush=True,
            )
            if attempt == max_retries:
                raise
            time.sleep(delay)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub",
        "routes": ["/", "/notes", "/health"],
    })


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                "SELECT id, title, content, created_at FROM notes ORDER BY id ASC;"
            )
            rows = cur.fetchall()
    return jsonify({"notes": rows})


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    content = (data.get("content") or "").strip()

    if not title or not content:
        return jsonify({"error": "Both 'title' and 'content' are required."}), 400

    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                INSERT INTO notes (title, content)
                VALUES (%s, %s)
                RETURNING id, title, content, created_at;
                """,
                (title, content),
            )
            note = cur.fetchone()
        conn.commit()

    return jsonify(note), 201


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000)
