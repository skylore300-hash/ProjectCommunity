from datetime import datetime
from pathlib import Path
import sqlite3

from flask import Flask, g, render_template


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "instance" / "community.db"


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["DATABASE"] = str(DB_PATH)

    # Ensure the instance directory exists before DB initialization.
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with app.app_context():
        init_db()

    @app.route("/")
    def index():
        return render_template("index.html", now=datetime.now())

    @app.teardown_appcontext
    def close_connection(_exception=None):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    return app


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db() -> None:
    db = get_db()
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            location TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    db.commit()


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
